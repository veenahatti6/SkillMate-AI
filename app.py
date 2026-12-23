# Import required libraries
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

# Load API key
load_dotenv()

# Initialize the LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# Create conversation history
chat_history = [
    SystemMessage(
        content="You are a helpful AI assistant. "
                "Explain everything in simple English."
    )
]

# Display welcome message
print("Welcome to my AI Chatbot!")
print("Type 'exit' to stop the conversation.")

# Start continuous conversation
while True:

    # Get user input
    question = input("\nYou: ")

    # Exit the chatbot
    if question.lower().strip() == "exit":
        print("AI: Goodbye!")
        break

    # Store the user's message
    chat_history.append(
        HumanMessage(content=question)
    )

    # Send conversation history to the LLM
    response = llm.invoke(chat_history)

    # Store the AI response
    chat_history.append(
        AIMessage(content=response.content)
    )

    # Display the AI response
    print("\nAI:", response.content)