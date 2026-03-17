"""import streamlit as st
from chatbot_model import get_bot_response
import time

# Page settings
st.set_page_config(page_title="AI Transformer Chatbot", page_icon="🤖",layout="wide")

# Title
st.title("🤖 AI Transformer Chatbot")
st.write("Powered by DialoGPT & HuggingFace Transformers")

# Sidebar
st.sidebar.title("Chatbot Settings")

st.sidebar.write("Model: DialoGPT-medium")

if st.sidebar.button("Clear Conversation"):
    st.session_state.messages = []

# Reset button
if st.button("🔄 Reset Chat"):
    st.session_state.messages = []

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:

    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):

        st.write(user_input)

    # AI thinking animation
    with st.spinner("🤖 AI is thinking..."):

        bot_response = get_bot_response(user_input)

    # Typing animation
    with st.chat_message("assistant"):

        message_placeholder = st.empty()

        full_response = ""

        for word in bot_response.split():

            full_response += word + " "

            time.sleep(0.05)

            message_placeholder.markdown(full_response)

    # Save bot response
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_response}
    )
    """

import streamlit as st
from chatbot_model import get_bot_response
import time

# Page configuration
st.set_page_config(
    page_title="AI Transformer Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Sidebar
st.sidebar.title("🤖 AI Chatbot Settings")

st.sidebar.write("Model: DialoGPT-medium")

if st.sidebar.button("🧹 Clear Chat"):
    st.session_state.messages = []

st.sidebar.markdown("---")
st.sidebar.write("Built with Transformers")

# Main title
st.title("🤖 AI Assistant")

st.write("Ask me anything!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your question...")

if user_input:

    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # AI thinking
    with st.spinner("AI is thinking..."):

        bot_response = get_bot_response(user_input)

    # Typing animation
    with st.chat_message("assistant"):

        message_placeholder = st.empty()

        full_response = ""

        for word in bot_response.split():

            full_response += word + " "

            time.sleep(0.04)

            message_placeholder.markdown(full_response)

    # Save bot response
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_response}
    )