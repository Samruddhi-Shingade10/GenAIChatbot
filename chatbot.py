
from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load the env variables
load_dotenv()

# streamlit page setup
st.set_page_config(
    page_title="FCT_ChatBot",
    page_icon="🗨️",
    layout="centered",
)

# Custom CSS Styling
st.markdown("""
<style>

/* Light Lavender, Pink and Blue Background */
.stApp {
    background: linear-gradient(
        120deg,
        #E6E6FA 0%,
        #FCE4EC 50%,
        #E3F2FD 100%
    );
    color: black;
}

/* Chat Text */
.stMarkdown p {
    color: black;
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)

st.title("💭 Generative AI ChatBot")

# Initiate chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Show chat history:
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Initialize the llm
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.0
)

# Input box:
user_prompt = st.chat_input("Ask Chatbot....")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(input=[
        {"role": "system", "content": "You are helpful Assistant"},
        *st.session_state.chat_history
    ])

    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)
