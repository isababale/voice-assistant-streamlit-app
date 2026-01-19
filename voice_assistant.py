import streamlit as st
from gtts import gTTS
import os
import tempfile
from io import BytesIO

# Set page config
st.set_page_config(
    page_title="Text to Speech App",
    page_icon="🔊",
    layout="centered"
)

# Title and description
st.title("🔊 Text to Speech Converter")
st.markdown("Type your message below and click 'Speak' to hear it aloud!")

# Initialize session state for text input and custom phrases
if 'current_text' not in st.session_state:
    st.session_state.current_text = ""
if 'custom_phrases' not in st.session_state:
    st.session_state.custom_phrases = []

# Create columns for language selection
col1, col2 = st.columns([3, 1])

with col1:
    # Text input area
    text_input = st.text_area(
        "Enter your text here:",
        height=150,
        placeholder="Type what you want to say...",
        value=st.session_state.current_text
    )

with col2:
    # Language selection
    language = st.selectbox(
        "Language:",
        options=[
            ("English", "en"),
            ("Hausa", "ha"),
            ("Spanish", "es"),
            ("French", "fr"),
            ("German", "de"),
            ("Italian", "it"),
            ("Portuguese", "pt"),
            ("Chinese", "zh"),
            ("Japanese", "ja"),
            ("Korean", "ko"),
            ("Arabic", "ar"),
            ("Hindi", "hi")
        ],
        format_func=lambda x: x[0]
    )

# Speed control slider (below the columns)
st.markdown("### 🎚️ Speech Speed")
speed = st.slider(
    "Adjust speaking speed:",
    min_value=0.5,
    max_value=2.0,
    value=1.0,
    step=0.1,
    help="1.0 is normal speed, lower is slower, higher is faster"
)

# Speak button
col_speak, col_clear = st.columns([3, 1])

with col_speak:
    speak_button = st.button("🔊 Speak", type="primary", use_container_width=True)

with col_clear:
    if st.button("🗑️ Clear", use_container_width=True):
        st.session_state.current_text = ""
        st.rerun()

if speak_button:
    if text_input.strip():
        try:
            # Determine if we should use slow mode (for speeds less than 0.9)
            use_slow = speed < 0.9
            
            # Generate speech directly to BytesIO (in-memory)
            tts = gTTS(text=text_input, lang=language[1], slow=use_slow)
            
            # Save to in-memory bytes buffer instead of file
            audio_buffer = BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)
            
            # For speed adjustment, we need to use pydub
            if speed != 1.0:
                try:
                    from pydub import AudioSegment
                    from pydub.playback import play
                    
                    # Load audio from buffer
                    audio = AudioSegment.from_mp3(audio_buffer)
                    
                    # Adjust speed by changing frame rate
                    # Speed up: increase frame rate, slow down: decrease frame rate
                    new_frame_rate = int(audio.frame_rate * speed)
                    audio_adjusted = audio._spawn(audio.raw_data, overrides={'frame_rate': new_frame_rate})
                    audio_adjusted = audio_adjusted.set_frame_rate(audio.frame_rate)
                    
                    # Export to buffer
                    adjusted_buffer = BytesIO()
                    audio_adjusted.export(adjusted_buffer, format='mp3')
                    adjusted_buffer.seek(0)
                    
                    st.audio(adjusted_buffer, format='audio/mp3', autoplay=True)
                except ImportError:
                    st.warning("⚠️ For speed adjustment, please install: pip install pydub")
                    st.audio(audio_buffer, format='audio/mp3', autoplay=True)
            else:
                st.audio(audio_buffer, format='audio/mp3', autoplay=True)
            
            st.success("✅ Speaking now!")
                
        except Exception as e:
            st.error(f"❌ Error generating speech: {str(e)}")
    else:
        st.warning("⚠️ Please enter some text first!")

# Quick phrases section
st.markdown("---")
st.subheader("Quick Phrases")

# Add custom phrase section
with st.expander("➕ Add Custom Phrase"):
    new_phrase = st.text_input("Enter a new phrase:", key="new_phrase_input")
    col_add, col_remove = st.columns(2)
    
    with col_add:
        if st.button("Add Phrase", use_container_width=True):
            if new_phrase.strip() and new_phrase not in st.session_state.custom_phrases:
                st.session_state.custom_phrases.append(new_phrase.strip())
                st.success(f"✅ Added: {new_phrase}")
                st.rerun()
            elif new_phrase in st.session_state.custom_phrases:
                st.warning("⚠️ Phrase already exists!")
            else:
                st.warning("⚠️ Please enter a phrase!")
    
    with col_remove:
        if st.session_state.custom_phrases:
            phrase_to_remove = st.selectbox(
                "Remove phrase:",
                options=st.session_state.custom_phrases,
                key="phrase_to_remove"
            )
            if st.button("Remove", use_container_width=True):
                st.session_state.custom_phrases.remove(phrase_to_remove)
                st.success(f"✅ Removed: {phrase_to_remove}")
                st.rerun()

st.markdown("**Default Phrases:**")

quick_phrases = [
    "Hello, how are you?",
    "Sannu, yaya kake?",  # Hausa greeting
    "Thank you very much",
    "Na gode sosai",  # Hausa thank you
    "Can you help me please?",
    "I'm fine, thanks",
    "Nice to meet you",
    "Goodbye",
    "Sai anjima",  # Hausa goodbye
    "Yes",
    "No"
]

cols = st.columns(4)
for idx, phrase in enumerate(quick_phrases):
    with cols[idx % 4]:
        if st.button(phrase, key=f"phrase_{idx}", use_container_width=True):
            st.session_state.current_text = phrase
            st.rerun()

# Display custom phrases if any exist
if st.session_state.custom_phrases:
    st.markdown("**Your Custom Phrases:**")
    cols_custom = st.columns(4)
    for idx, phrase in enumerate(st.session_state.custom_phrases):
        with cols_custom[idx % 4]:
            if st.button(phrase, key=f"custom_phrase_{idx}", use_container_width=True):
                st.session_state.current_text = phrase
                st.rerun()

# Instructions
with st.expander("ℹ️ How to use"):
    st.markdown("""
    1. **Type your message** in the text box above
    2. **Select a language** if needed (default is English, Hausa is also available)
    3. **Adjust speed** using the slider (0.5x to 2.0x)
    4. **Click the 'Speak' button** to hear your text
    5. Use **Quick Phrases** for common expressions (including Hausa phrases)
    
    **Tip:** You can also download the audio using the three dots on the audio player!
    
    **Note:** For advanced speed control (fine-tuning beyond slow/normal), install pydub:
    ```
    pip install pydub
    ```
    You'll also need ffmpeg installed on your system for full speed adjustment.
    """)

# Footer
st.markdown("---")
st.markdown("Made with ❤️ to help communication")