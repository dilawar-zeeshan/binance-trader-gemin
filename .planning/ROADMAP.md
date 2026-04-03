# ROADMAP: AI-Assisted Crypto Trader

## Phase 1: Foundation & Auth
- [ ] Initialize project structure and Python `venv`.
- [ ] Setup Supabase project and database schema.
- [ ] Implement Supabase Auth integration.
- [ ] Setup Config management (.env loader).

## Phase 2: Core Integration (Binance & Gemini)
- [ ] Implement `trader.py` with ccxt (Fetch balance, Get prices, Execute orders).
- [ ] Implement `ai.py` with Gemini (Prompting, Structured JSON parsing).
- [ ] Basic CLI/Test script to verify API connections.

## Phase 3: Dashboard & Monitoring
- [ ] Implement Main Dashboard view (Balance, P/L, Bot Status).
- [ ] Implement Trade History view (`/trades`).
- [ ] Implement AI Decision Log view (`/decisions`).

## Phase 4: Control & Manual Trading
- [ ] Add control buttons (Start/Pause/Restart) to Dashboard.
- [ ] Implement Manual Trade Form (Buy/Sell).
- [ ] Implement Emergency "Close All Positions" logic.

## Phase 5: Agent Logic & Safety
- [ ] Build background trading loop (`bot.py`).
- [ ] Integrate safety rules (Confidence threshold, Balance cap, Frequency limit).
- [ ] Implement Stop-loss (3%) and Take-profit (2%) logic.
- [ ] Add Dry-run mode toggle.

## Phase 6: Refinement & Deployment
- [ ] Premium CSS styling and micro-animations.
- [ ] Setup logging and error reporting system.
- [ ] Prepare for PythonAnywhere deployment (WSGI, Tasks).
