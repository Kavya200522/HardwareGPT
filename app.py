
import streamlit as st
from ai_assistant import ask_hardware_assistant

st.set_page_config(
    page_title="HardwareGPT",
    page_icon="💻",
    layout="centered"
)

st.title("💻 HardwareGPT")
st.caption("Your AI-powered laptop hardware assistant")

st.markdown(
    "Ask questions about your laptop's RAM, CPU, storage, GPU and battery."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

# Display previous messages.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept a new question.
question = st.chat_input("Ask about your laptop hardware...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("HardwareGPT is thinking..."):
            answer = ask_hardware_assistant(
                question,
                st.session_state.conversation_history
            )
        st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# Clear conversation.
if st.button("Clear conversation"):
    st.session_state.messages = []
    st.session_state.conversation_history = []
    st.rerun()
