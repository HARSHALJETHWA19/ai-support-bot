import streamlit as st
import requests

API_URL = "http://localhost:8000/ask"

st.title("🤖 AI Support Chatbot")

user_input = st.text_input("Ask a question:")

if st.button("Send") and user_input:
    response = requests.get(API_URL, params={"q": user_input})
    st.write("**Bot:**", response.json()["answer"])
