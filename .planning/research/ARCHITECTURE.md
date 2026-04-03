# RESEARCH: Architecture

## Summary
A modular Python/Flask application with a background thread for the trading agent.

## Components
1. **Flask Web App**: Handles routing, authentication, and the dashboard UI.
2. **Supabase BaaS**: Managed PostgreSQL database and Auth service.
3. **Trading Agent (bot.py)**: A background loop that executes every X hours.
4. **Exchange Handler (trader.py)**: Wraps ccxt for Binance interaction.
5. **AI Helper (ai.py)**: Handles Gemini API calls and prompt engineering.
6. **Config Manager**: Loads keys and settings from `.env` and SQLite.

## Data Flow
1. User logs in -> Session created.
2. Dashboard fetches data from Supabase and Binance API.
3. Background Agent wakes up -> Fetches market data via Trader -> Sends context to AI.
4. AI returns decision -> Agent validates -> Executes trade.
5. Every action is logged to Supabase.

## Build Order
1. **Foundation**: Project structure, Config, and SQLite Models.
2. **Auth**: Secure login system.
3. **Exchange & AI**: Basic wrapper for Binance and Gemini.
4. **Dashboard UI**: Basic layout and status display.
5. **Agent Logic**: The trading loop and safety checks.
6. **Refinement**: Premium CSS, manual trade forms, and emergency buttons.

## Confidence
- High: This modular approach is standard for small-scale trading bots.
