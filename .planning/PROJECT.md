# PROJECT: AI-Assisted Crypto Trading System

Build a Python-based AI-assisted crypto trading system with a web dashboard and manual control.

## Goal
Create a safe, low-frequency crypto trading agent using Binance API and Gemini AI, with a secure web interface to monitor, control, and override the agent.

## Core Features
1. **Authentication System**: Flask-based login, secure hashing, session-based, single admin user.
2. **Dashboard UI**: Home (Balance, P/L, Status, Open positions), Trades history, AI Decisions log.
3. **Manual Control**: Start/Pause/Restart, Manual buy/sell, Emergency "Close All Positions".
4. **Agent Control**: Background loop, controlled via dashboard flag.
5. **Trading System**: ccxt (Binance), Spot only, max 1-2 trades/day, 20-30% balance, confidence > 0.6.
6. **AI Decision System**: Gemini API, max 2 calls/day, structured JSON output.
7. **Database & BaaS**: Supabase (PostgreSQL, Auth).
8. **Logging**: Trades, AI decisions, errors, balance snapshots (stored in Supabase).
...
11. **Environment**: Python `venv` for dependency isolation.
9. **Safety**: Dry-run mode, error handling, stop-loss (3%), take-profit (2%).
10. **Deployment**: PythonAnywhere, Flask app + background worker.

## Requirements

### Active
- [ ] Implement Authentication System
- [ ] Develop Dashboard UI
- [ ] Create Manual Control Panel
- [ ] Build Agent Control Logic
- [ ] Integrate Binance API (ccxt)
- [ ] Implement AI Decision System (Gemini)
- [ ] Setup Supabase Project (Database & Auth)
- [ ] Initialize Python `venv` and install dependencies
- [ ] Implement Logging & Transparency
- [ ] Add Safety Features
- [ ] Configure Deployment for PythonAnywhere

### Validated
(None yet)

### Out of Scope
- High-frequency trading
- Futures/Margin trading
- Multi-user support

## Key Decisions
| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Flask | Simple, lightweight, fits PythonAnywhere | Pending |
| ccxt | Universal crypto library | Pending |
| Gemini AI | Powerful AI for decision making | Pending |
| Supabase | Robust BaaS with PostgreSQL and Auth | Pending |
| venv | Dependency isolation for PythonAnywhere | Pending |

---
*Last updated: 2026-03-27 after initialization*
