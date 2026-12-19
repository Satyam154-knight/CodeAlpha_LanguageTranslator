
import streamlit as st
import requests
from gtts import gTTS
from io import BytesIO

st.set_page_config(
    page_title="LinguaAI",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 LinguaAI - Smart Language Translator")
st.caption("Translate. Connect. Communicate.")

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Russian": "ru",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Urdu": "ur",
    "Portuguese": "pt"
}

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Source Language",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

text = st.text_area(
    "Enter Text",
    height=200,
    placeholder="Enter your text here..."
)

st.caption(f"Characters: {len(text)}")

if st.button("🌐 Translate Now", type="primary",
             use_container_width=True):

    st.session_state.pop("result", None)

    if not text.strip():
        st.warning("Please enter some text.")

    elif len(text.encode("utf-8")) > 500:
        st.warning("Please enter shorter text. API limit is 500 bytes.")

    else:
        try:
            with st.spinner("Translating..."):

                if source == target:
                    result = text

                else:
                    url = "https://api.mymemory.translated.net/get"

                    params = {
                        "q": text,
                        "langpair": (
                            f"{languages[source]}|{languages[target]}"
                        )
                    }

                    response = requests.get(
                        url, params=params, timeout=20
                    )

                    response.raise_for_status()
                    data = response.json()

                    if str(data.get("responseStatus")) != "200":
                        raise Exception(
                            data.get("responseDetails", "API error")
                        )

                    result = data["responseData"]["translatedText"]

                st.session_state["result"] = result
                st.session_state["target"] = languages[target]

            st.success("Translation completed successfully!")

        except Exception as e:
            st.error(f"Translation failed: {e}")

if "result" in st.session_state:

    st.subheader("Translated Text")

    st.code(st.session_state["result"], language=None)

    col3, col4 = st.columns(2)

    with col3:
        st.download_button(
            "📥 Download Translation",
            data=st.session_state["result"],
            file_name="translation.txt",
            mime="text/plain"
        )

    with col4:
        if st.button("🔊 Listen to Translation"):
            try:
                audio = BytesIO()

                tts = gTTS(
                    text=st.session_state["result"],
                    lang=st.session_state["target"]
                )

                tts.write_to_fp(audio)
                audio.seek(0)

                st.audio(audio, format="audio/mp3")

            except Exception:
                st.warning("Audio is unavailable.")

st.divider()
st.caption("Developed by Pavnesh Yadav | CodeAlpha AI Internship")
st.caption("Powered by MyMemory Translation API")
