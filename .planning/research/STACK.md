# RESEARCH: Stack

## Summary
The system will be built using a robust, lightweight Python stack suitable for deployment on PythonAnywhere.

## Recommended Stack (2025)
- **Language**: Python 3.10+
- **Web Framework**: Flask 3.0+ (Simple, easy to deploy)
- **Database & Auth**: Supabase (PostgreSQL + Supabase Auth)
- **Database Client**: `supabase-py`
- **Environment**: Python `venv`
- **Trading Library**: ccxt (Standard library for crypto exchange APIs)
- **AI Integration**: google-generativeai (Official Gemini API client)
- **Environment Management**: python-dotenv (Secure credential handling)
- **Background Tasks**: threading (Simple background loop for agent) or APScheduler
- **UI Styling**: Vanilla CSS (Premium, responsive design)

## Rationale
- **Flask**: Lower overhead than Django; perfect for single-user admin dashboards.
- **SQLite**: No need for a separate database server (Postgres/MySQL), simplifying PythonAnywhere setup.
- **ccxt**: Provides a unified interface for Binance and other exchanges, making it future-proof.
- **Gemini**: High reasoning capability for trading decisions with a generous free tier for low-frequency use.

## Confidence
- High: This stack is well-supported and fits the PythonAnywhere environment perfectly.
