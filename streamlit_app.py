# Import required libraries
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

# Load API key
load_dotenv()

# Configure web page
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Display title
st.title("🤖 My AI Chatbot")
st.caption("Powered by LangChain, Groq and GPT-OSS")

# Initialize the LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# Initialize conversation memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
question = st.chat_input("Ask me anything...")

if question:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(question)

    # Prepare conversation history
    chat_history = [
        SystemMessage(
            content="You are a helpful AI assistant. "
                    "Explain in simple English."
        )
    ]

    for message in st.session_state.messages:
        if message["role"] == "user":
            chat_history.append(
                HumanMessage(content=message["content"])
            )
        else:
            chat_history.append(
                AIMessage(content=message["content"])
            )

    # Generate and display AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = llm.invoke(chat_history)
            answer = response.content
            st.markdown(answer)

    # Store AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })