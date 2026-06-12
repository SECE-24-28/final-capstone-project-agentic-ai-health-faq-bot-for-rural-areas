import streamlit as st
from voice import speech_to_text, text_to_speech
from translator import translate_to_english

st.set_page_config(page_title="AI Health Bot", layout="wide")

st.title("🏥 Agentic AI Health FAQ Bot")

# -----------------------------
# SESSION STATE
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# PLACEHOLDER BACKEND
# -----------------------------
def get_bot_response(user_input):
    return "🔄 Backend AI processing will be integrated soon..."

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("Settings")

language = st.sidebar.selectbox(
    "Preferred Language",
    ["English", "Tamil"]
)

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# -----------------------------
# DISPLAY CHAT HISTORY
# -----------------------------
for role, text in st.session_state.messages:
    with st.chat_message(role):
        st.write(text)

# -----------------------------
# VOICE INPUT
# -----------------------------
if st.button("🎤 Speak"):
    spoken_text = speech_to_text()

    if spoken_text and not spoken_text.startswith("Error"):

        translated_text = translate_to_english(spoken_text)

        st.session_state.messages.append(
            ("user", spoken_text)
        )

        bot_reply = get_bot_response(translated_text)

        st.session_state.messages.append(
            ("assistant", bot_reply)
        )

        text_to_speech(bot_reply)

        st.rerun()

# -----------------------------
# CHAT INPUT
# -----------------------------
user_input = st.chat_input("Ask your health question...")

if user_input:

    st.session_state.messages.append(
        ("user", user_input)
    )

    translated_text = translate_to_english(user_input)

    bot_reply = get_bot_response(translated_text)

    st.session_state.messages.append(
        ("assistant", bot_reply)
    )

    text_to_speech(bot_reply)

    st.rerun()