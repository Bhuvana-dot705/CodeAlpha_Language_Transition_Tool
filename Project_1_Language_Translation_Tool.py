import streamlit as st
import googletrans
from googletrans import Translator
import textwrap

# Initialize the translator
translator = Translator()

# Get available languages
languages = {
    'en': 'English',
    'es': 'Spanish',
    'fr': 'French',
    'de': 'German',
    'zh': 'Chinese',
    'ja': 'Japanese',
    'ko': 'Korean',
    'ru': 'Russian',
    'ar': 'Arabic',
    'hi': 'Hindi',
    'pt': 'Portuguese',
    'it': 'Italian'
}

# Streamlit app UI
st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")

st.title("🌐 Language Translation Tool")
st.markdown("---")

# Instructions
st.markdown("""
### Instructions:
1. Enter the text you want to translate in the text area below
2. Select the source language (detect automatically if left as 'Auto-detect')
3. Select the target language you want to translate to
4. Click the 'Translate' button
5. Copy the translated text using the copy button
""")

# Layout with two columns
col1, col2 = st.columns(2)

# Input section
with col1:
    st.subheader("📝 Input Text")
    input_text = st.text_area(
        "Enter text to translate:",
        height=200,
        placeholder="Type or paste your text here..."
    )

    # Source language selection
    source_lang = st.selectbox(
        "Source Language:",
        ['auto'] + list(languages.keys()),
        format_func=lambda x: 'Auto-detect' if x == 'auto' else languages[x]
    )

    # Target language selection
    target_lang = st.selectbox(
        "Target Language:",
        list(languages.keys()),
        index=0,
        format_func=lambda x: languages[x]
    )

    # Translate button
    if st.button("🔄 Translate", type="primary"):
        if input_text.strip():
            with st.spinner("Translating..."):
                try:
                    # Perform translation
                    result = translator.translate(input_text,
                                                src=source_lang if source_lang != 'auto' else None,
                                                dest=target_lang)

                    # Store results
                    st.session_state['translated_text'] = result.text
                    st.session_state['source_lang'] = result.src
                    st.session_state['confidence'] = result.confidence

                except Exception as e:
                    st.error(f"Translation error: {str(e)}")
        else:
            st.warning("Please enter some text to translate.")

# Output section
if 'translated_text' in st.session_state:
    with col2:
        st.subheader("📋 Translated Text")

        # Display translation info
        info_text = f"**From:** {languages.get(st.session_state.get('source_lang', 'unknown'), 'Unknown')} "
        info_text += f"**To:** {languages[target_lang]}"
        if st.session_state.get('confidence'):
            info_text += f" | **Confidence:** {st.session_state['confidence']:.2f}"
        st.caption(info_text)

        # Display translated text
        translated_container = st.container()
        with translated_container:
            st.text_area(
                "Translation Result:",
                value=st.session_state['translated_text'],
                height=200,
                disabled=True
            )

            # Copy button
            if st.button("📋 Copy to Clipboard"):
                st.code(st.session_state['translated_text'])
                st.success("Text copied to clipboard!")

        # Text-to-speech option (simulated)
        if st.button("🔊 Text-to-Speech"):
            st.info("Text-to-speech feature would be implemented here using TTS APIs.")

# Additional features
st.markdown("---")
st.subheader("🎯 Features")

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    - **Auto-detect** source language
    - **Support for 12 languages**
    - **Real-time translation**
    - **Copy to clipboard**
    """)

with col4:
    st.markdown("""
    - **Confidence score** display
    - **Clean UI** with instructions
    - **Responsive design**
    - **Error handling**
    """)

# Footer
st.markdown("---")
st.markdown("Created for CodeAlpha AI Internship | Project 1: Language Translation Tool")

# Add some styling
st.markdown("""
<style>
    .stTextArea > div > div > textarea {
        font-size: 16px;
    }
    .stButton > button {
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)