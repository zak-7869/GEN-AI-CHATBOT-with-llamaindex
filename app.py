import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Groq LangChain Chat", page_icon="⚡")
st.title("Groq-Powered LangChain Chatbot")

# Initialize the Groq Model
# Ensure your .env file has GROQ_API_KEY=your_key_here
llm = ChatGroq(
    temperature=0.7, 
    groq_api_key=os.getenv("GROQ_API_KEY"), 
    model_name="llama-3.3-70b-versatile"
)

# Session State for History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display Chat History
for message in st.session_state.chat_history:
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(message.content)

# User Input
if prompt := st.chat_input("How can I help?"):
    # Add user message to history
    st.session_state.chat_history.append(HumanMessage(content=prompt))
    
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Response
    with st.chat_message("assistant"):
        # We pass the full history so the model has context
        response = llm.invoke(st.session_state.chat_history)
        full_response = response.content
        st.markdown(full_response)
    
    # Add assistant message to history
    st.session_state.chat_history.append(AIMessage(content=full_response))