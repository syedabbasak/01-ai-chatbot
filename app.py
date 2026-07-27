import streamlit as st

from src.llm import get_response


st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Chatbot")

st.write("Ask me anything!")

# -------------------------
# Initialize conversation
# -------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------
# Display previous messages
# -------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -------------------------
# User Input
# -------------------------

user_prompt = st.chat_input("Type your message...")

if user_prompt:

    # Store user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    # Show user message

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = get_response(st.session_state.messages)

        st.markdown(answer)

    # Store assistant response

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )