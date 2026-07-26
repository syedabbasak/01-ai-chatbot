import streamlit as st

from src.llm import get_response


st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Chatbot")

st.write("Ask me anything!")

user_input = st.text_input("Enter your question:")

if st.button("Generate Response"):

    if user_input.strip():

        with st.spinner("Thinking..."):

            answer = get_response(user_input)

        st.success("Response")

        st.write(answer)

    else:

        st.warning("Please enter a question.")