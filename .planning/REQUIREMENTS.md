# REQUIREMENTS: AI-Assisted Crypto Trader

## Core Value
A safe, low-frequency trading system that combines AI decision-making with human oversight and absolute control.

## Feature Set

### 1. Authentication & Security
- [ ] Supabase Auth integration (via `supabase-py` or Flask session sync).
- [ ] Session-based access for all dashboard routes.
- [ ] Environment-based secret management.

### 2. Dashboard UI
- [ ] Home view: Balance (USDT/Assets), P/L charts/stats, Bot status.
- [ ] Trade Log: Searchable table of past executions.
- [ ] Decision Log: Detailed view of Gemini's logic and data inputs.

### 3. Trading & AI
- [ ] Binance integration via ccxt for spot markets.
- [ ] Gemini API integration for market sentiment/decision analysis.
- [ ] Supabase PostgreSQL integration for trades and logs.

### 4. Manual Control
- [ ] Buttons: Start, Pause, Restart.
- [ ] Manual trade form: symbol, side, amount.
- [ ] Emergency "Close All" button to liquidate all active positions to USDT.

### 5. Safety & System
- [ ] Maximum 1-2 trades/day hard-limit.
- [ ] 20-30% balance cap per trade.
- [ ] AI confidence threshold (0.6).
- [ ] Automatic Stop-loss (3%) and Take-profit (2%).

## Constraints
- **Environment**: PythonAnywhere (Single-worker compatible).
- **Quota**: Stay within Gemini free tier limits.
- **Latency**: No high-frequency requirements; UI should be responsive but not real-time.

## Out of Scope
- Multiple trading accounts.
- Futures, Margin, or Options trading.
- Public/Multi-user access.
