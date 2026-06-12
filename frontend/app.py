# DEBUG CHANGE FOR GIT TEST
import streamlit as st
from voice import speech_to_text

st.set_page_config(page_title="Health Bot", layout="wide")

st.title("🏥 Agentic AI Health FAQ Bot")

# -----------------------------
# SESSION STATE
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# SMART MOCK RESPONSE (FRONTEND ONLY)
# -----------------------------
def get_bot_response(user_input):
    text = user_input.lower()

    # simple emergency detection
    if "chest pain" in text or "difficulty breathing" in text:
        return "⚠ Emergency detected. Please seek immediate medical attention."

    # basic FAQ simulation (frontend demo only)
    if "fever" in text:
        return "Fever is a temporary rise in body temperature usually due to infection. Stay hydrated and rest."

    if "headache" in text:
        return "Headache may be caused by stress, dehydration, or lack of sleep."

    # default fallback (backend placeholder)
    return "🔄 Sending request to AI backend (Gemini + RAG)..."

# -----------------------------
# VOICE INPUT
# -----------------------------
if st.button("🎤 Speak"):
    spoken_text = speech_to_text()

    st.session_state.messages.append(("user", spoken_text))

    with st.chat_message("user"):
        st.write(spoken_text)

    bot_reply = get_bot_response(spoken_text)

    st.session_state.messages.append(("assistant", bot_reply))

    with st.chat_message("assistant"):
        st.write(bot_reply)

# -----------------------------
# CHAT HISTORY DISPLAY
# -----------------------------
for role, text in st.session_state.messages:
    with st.chat_message(role):
        st.write(text)

# -----------------------------
# TEXT INPUT
# -----------------------------
user_input = st.chat_input("Ask your health question...")

if user_input:
    st.session_state.messages.append(("user", user_input))

    with st.chat_message("user"):
        st.write(user_input)

    bot_reply = get_bot_response(user_input)

    st.session_state.messages.append(("assistant", bot_reply))

    with st.chat_message("assistant"):
        st.write(bot_reply)
print("Git test change")