from llama_index.llms.groq import Groq
import streamlit as st
from dotenv import load_dotenv
import os


# Load environment variables
load_dotenv()

st.title("Groq + LlamaIndex Chat")

llm = Groq(model="llama-3.3-70b-versatile",
    temperature=0.7, 
    groq_api_key=os.getenv("GROQ_API_KEY" ))

if "chat_engine" not in st.session_state:
    # In a real RAG app, you'd index your documents here
    st.session_state.chat_engine = llm

if prompt := st.chat_input("Ask me anything:"):
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Simple completion example
    response = llm.complete(prompt)
    
    with st.chat_message("assistant"):
        st.markdown(response.text)