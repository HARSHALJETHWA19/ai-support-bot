# 🤖 AI Support Bot

This is a simple AI-powered support bot demo using FastAPI, Streamlit, and Telegram.

## 🚀 How to Run

1. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```

2. Start backend:
   ```bash
   uvicorn backend.app:app --reload --port 8000
   ```

3. Ingest your FAQ:
   ```bash
   python backend/ingest.py
   ```

4. Run frontend demo:
   ```bash
   streamlit run frontend/streamlit_app.py
   ```

5. Or start Telegram bot:
   ```bash
   python telegram_bot/bot.py
   ```
