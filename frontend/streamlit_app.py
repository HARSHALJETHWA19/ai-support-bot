import os
from dotenv import load_dotenv
load_dotenv()
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000")

import streamlit as st
import requests

API_URL = "http://backend:8000/ask"

st.title("🤖 AI Support Chatbot")

user_input = st.text_input("Ask a question:")

if st.button("Send") and user_input:
    response = requests.get(API_URL, params={"q": user_input})
    st.write("**Bot:**", response.json()["answer"])
