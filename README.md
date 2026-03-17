# AI Transformer Chatbot 🤖

This project is an AI-powered chatbot built using Transformer models. The chatbot can understand user queries, generate conversational responses, and retrieve factual information from Wikipedia.

## Technologies Used

- Python
- HuggingFace Transformers
- DialoGPT
- Streamlit
- PyTorch
- Wikipedia API

## Features

- Transformer-based conversational AI
- Context-aware chat memory
- Knowledge retrieval from Wikipedia
- Interactive web interface
- Typing animation
- Chat reset option

## Project Structure

AI_Transformer_Chatbot
│
├── chatbot_model.py
├── app.py
├── requirements.txt
├── README.md

## Installation

Clone the repository and install dependencies.

pip install -r requirements.txt

## Run the Application

streamlit run app.py

Then open:

http://localhost:8501

## Example Conversation

User: What is Machine Learning?  
Bot: Machine learning is a branch of artificial intelligence that allows systems to learn from data.

## Future Improvements

- Add voice input
- Add document question answering
- Deploy online