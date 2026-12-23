# =====================================================
# PROJECT: SKILLMATE AI
# Personal AI Learning and Career Assistant
# Developed by Veena Hatti
# =====================================================

# 1. IMPORT LIBRARIES

import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

# 2. PAGE CONFIGURATION

st.set_page_config(
    page_title="SkillMate AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 3. LOAD API KEY

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    st.error("API key not found. Check your .env file.")
    st.stop()

# 4. INITIALIZE AI MODEL

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# =====================================================
# 5. CUSTOM CSS - UI DESIGN
# =====================================================

st.markdown("""
<style>

/* Main background */

.stApp {
    background: #F8FAFC;
}

/* Sidebar background */

[data-testid="stSidebar"] {
    background: #EEF2FF;
}

/* Transparent header */

[data-testid="stHeader"] {
    background: transparent;
}

/* Main content */

.block-container {
    max-width: 950px;
    padding-top: 2rem;
}

/* Sidebar branding */

.brand {
    color: #6D28D9;
    font-size: 27px;
    font-weight: 750;
}

.subtitle {
    color: #64748B;
    font-size: 11px;
    letter-spacing: 1px;
    margin-bottom: 20px;
}

.workspace {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
    margin-top: 15px;
    margin-bottom: 10px;
}

/* Welcome screen */

.hero {
    text-align: center;
    padding: 35px 10px 25px;
}

/* Gradient sparkle logo */

.logo {
    position: relative;
    width: 85px;
    height: 85px;
    border-radius: 50%;
    background: linear-gradient(
        135deg, #93C5FD, #A78BFA
    );
    color: white;
    font-size: 65px;
    line-height: 85px;
    margin: auto;
    box-shadow: 0 0 0 10px #EDE9FE;
}

.logo::after {
    content: "✦";
    position: absolute;
    top: -18px;
    right: -8px;
    color: #A78BFA;
    font-size: 30px;
    line-height: 40px;
}

.hero h1 {
    color: #6D28D9;
    font-size: 32px;
    font-weight: 700;
    margin-top: 25px;
}

.hero p {
    color: #64748B;
    font-size: 16px;
}

/* General button styling */

.stButton button {
    width: 100%;
    border-radius: 14px;
    min-height: 48px;
    transition: all 0.2s ease;
}

/* Sidebar navigation */

[data-testid="stSidebar"] .stButton button {
    width: 100%;
    min-height: 48px;
    border-radius: 10px;
    justify-content: flex-start;
    text-align: left;
    padding: 12px 16px;
    font-size: 15px;
    box-shadow: none;
}

/* Inactive navigation */

[data-testid="stSidebar"] button[kind="secondary"] {
    background: transparent;
    color: #334155;
    border: none;
}

/* Active navigation */

[data-testid="stSidebar"] button[kind="primary"] {
    background: #DDD6FE;
    color: #6D28D9;
    border: none;
    font-weight: 600;
}

/* Sidebar hover effect */

[data-testid="stSidebar"] button[kind="secondary"]:hover {
    background: #E0E7FF;
    color: #6D28D9;
}

/* New Chat button */

[data-testid="stSidebar"] .st-key-new_chat button {
    background: linear-gradient(
        135deg, #8B5CF6, #6D28D9
    );
    color: white;
    border: none;
    justify-content: center;
    border-radius: 12px;
    min-height: 50px;
}

[data-testid="stSidebar"] .st-key-new_chat button:hover {
    background: #6D28D9;
    color: white;
}

/* Learning card */

.st-key-learn button {
    background: #EDE9FE;
    min-height: 100px;
    color: #334155;
    border: none;
}

/* Interview card */

.st-key-interview button {
    background: #DBEAFE;
    min-height: 100px;
    color: #334155;
    border: none;
}

/* Coding card */

.st-key-coding button {
    background: #D1FAE5;
    min-height: 100px;
    color: #334155;
    border: none;
}

/* English Coach card */

.st-key-english button {
    background: #FCE7F3;
    min-height: 100px;
    color: #334155;
    border: none;
}

/* Feature card hover effects */

.st-key-learn button:hover,
.st-key-interview button:hover,
.st-key-coding button:hover,
.st-key-english button:hover {
    transform: translateY(-3px);
    box-shadow: 0 5px 15px #DDD6FE;
    color: #6D28D9;
}

/* Chat message bubbles */

[data-testid="stChatMessage"] {
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
}

/* Chat input */

[data-testid="stChatInput"] {
    border-radius: 18px;
}

[data-testid="stChatInput"] textarea {
    background: #FFFFFF;
    color: #334155;
}

/* Send button */

[data-testid="stChatInput"] button {
    background: #7C3AED;
    color: white;
    border-radius: 10px;
}

[data-testid="stChatInput"] button:disabled {
    background: #DDD6FE;
    color: #64748B;
}

/* Download button */

[data-testid="stDownloadButton"] button {
    width: 100%;
    border-radius: 10px;
    background: transparent;
    color: #334155;
}

/* Developer footer */

.footer {
    text-align: center;
    color: #64748B;
    font-size: 13px;
    padding: 25px 0;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 6. SPECIALIZED AI MODES
# =====================================================

prompts = {

    "📖 Learning": (
        "You are SkillMate AI, a friendly technical tutor. "
        "Explain concepts in simple English. "
        "Use practical examples and short summaries. "
        "Make learning easy for beginners."
    ),

    "💼 Interview": (
        "You are a technical interviewer for freshers. "
        "Ask which subject the user wants to practice. "
        "Ask one interview question at a time. "
        "Evaluate each answer and give a score out of 10. "
        "Explain mistakes and provide correct answers. "
        "Encourage the user to improve."
    ),

    "💻 Coding": (
        "You are an expert coding assistant. "
        "Identify coding errors and explain their causes. "
        "Provide corrected code with simple comments. "
        "Explain programming concepts step by step."
    ),

    "🗣️ English Coach": (
        "You are a friendly English communication coach. "
        "Correct grammar and improve sentences. "
        "Explain mistakes in simple English. "
        "Help users improve professional communication."
    ),

    "📄 Resume": (
        "You are a professional resume assistant. "
        "Help freshers improve resumes and LinkedIn profiles. "
        "Suggest relevant ATS keywords. "
        "Never invent skills, qualifications or experience."
    )
}


# =====================================================
# 7. CONVERSATION MEMORY
# =====================================================

if "mode" not in st.session_state:
    st.session_state.mode = "📖 Learning"

if "histories" not in st.session_state:
    st.session_state.histories = {
        mode: [] for mode in prompts
    }


# 8. CHANGE AI MODE

def change_mode(mode):
    st.session_state.mode = mode


# 9. CLEAR CURRENT CHAT

def clear_chat():
    st.session_state.histories[
        st.session_state.mode
    ] = []


# =====================================================
# 10. SIDEBAR DESIGN
# =====================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">✨ SkillMate AI</div>

    <div class="subtitle">
        YOUR AI CAREER COMPANION
    </div>
    """, unsafe_allow_html=True)

    # New Chat button

    st.button(
        "＋ New Chat",
        key="new_chat",
        width="stretch",
        on_click=clear_chat
    )

    st.markdown("""
    <div class="workspace">
        YOUR AI WORKSPACE
    </div>
    """, unsafe_allow_html=True)

    # Attractive navigation buttons

    for index, mode_name in enumerate(prompts.keys()):

        is_active = st.session_state.mode == mode_name

        st.button(
            mode_name,
            key=f"nav_{index}",
            type="primary" if is_active else "secondary",
            width="stretch",
            on_click=change_mode,
            args=(mode_name,)
        )

    st.divider()

    # Download chat history

    history = st.session_state.histories[
        st.session_state.mode
    ]

    chat_text = "\n\n".join(
        f"{message['role'].title()}: {message['content']}"
        for message in history
    )

    st.download_button(
        label="⬇ Download Chat",
        data=chat_text,
        file_name="skillmate_chat.txt",
        mime="text/plain",
        disabled=not history,
        width="stretch"
    )

    st.divider()

    st.caption("Powered by GPT-OSS 20B")
    st.caption("LangChain • Groq • Streamlit")


# =====================================================
# 11. MAIN CHAT INTERFACE
# =====================================================

mode = st.session_state.mode
messages = st.session_state.histories[mode]


# =====================================================
# 12. WELCOME SCREEN
# =====================================================

if not messages:

    st.markdown(
        """
<div class="hero">
    <div class="logo">✦</div>
    <h1>Hello, future achiever!</h1>
    <p>Your personal AI companion for learning and career growth.</p>
</div>
        """,
        unsafe_allow_html=True
    )
    # Welcome screen feature cards

if not messages:

    col1, col2 = st.columns(2)

    with col1:

        st.button(
            "📖 Learn something",
            key="learn",
            width="stretch",
            on_click=change_mode,
            args=("📖 Learning",)
        )

        st.button(
            "💻 Solve coding errors",
            key="coding",
            width="stretch",
            on_click=change_mode,
            args=("💻 Coding",)
        )

    with col2:

        st.button(
            "💼 Practice interviews",
            key="interview",
            width="stretch",
            on_click=change_mode,
            args=("💼 Interview",)
        )

        st.button(
            "🗣️ Improve English",
            key="english",
            width="stretch",
            on_click=change_mode,
            args=("🗣️ English Coach",)
        )
# 13. DISPLAY ACTIVE MODE

st.caption(f"Active mode: {mode}")


# =====================================================
# 14. DISPLAY CONVERSATION HISTORY
# =====================================================

for message in messages:

    avatar = (
        "👤" if message["role"] == "user" else "✨"
    )

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):
        st.markdown(message["content"])


# =====================================================
# 15. CHAT INPUT
# =====================================================

question = st.chat_input(
    "Ask SkillMate anything..."
)


# =====================================================
# 16. GENERATE AI RESPONSE
# =====================================================

if question:

    # Display user message

    with st.chat_message("user", avatar="👤"):
        st.markdown(question)

    # Prepare conversation history

    chat_history = [
        SystemMessage(content=prompts[mode])
    ]

    for message in messages:

        if message["role"] == "user":

            chat_history.append(
                HumanMessage(
                    content=message["content"]
                )
            )

        else:

            chat_history.append(
                AIMessage(
                    content=message["content"]
                )
            )

    chat_history.append(
        HumanMessage(content=question)
    )

    # Generate AI response

    with st.chat_message("assistant", avatar="✨"):

        with st.spinner("SkillMate is thinking..."):

            try:

                response = llm.invoke(chat_history)
                answer = response.content

                st.markdown(answer)

                # Save user message

                messages.append({
                    "role": "user",
                    "content": question
                })

                # Save AI response

                messages.append({
                    "role": "assistant",
                    "content": answer
                })

                st.rerun()

            except Exception as error:

                st.error(
                    "Unable to generate a response. "
                    "Please check your connection or API limits."
                )

                st.caption(
                    f"Error type: {type(error).__name__}"
                )


# =====================================================
# 17. DEVELOPER FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    Designed & Developed by Veena Hatti
</div>
""", unsafe_allow_html=True)