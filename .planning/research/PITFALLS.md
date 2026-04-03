# RESEARCH: Pitfalls

## Summary
The system must be built with several critical safety-first strategies to avoid common traps in crypto trading bots.

## Critical Mistakes & Prevention
- **API Key Leak**: Never hard-code Binance/Gemini keys.
    - *Prevention*: Use `.env` and `.gitignore`. Use a config object to load keys.
- **Rate Limiting**: Binance has strict rate limits.
    - *Prevention*: Implement exponential backoff or simply limit the agent to 12-hour intervals.
- **SQLite Concurrency**: Multiple processes/threads writing to SQLite can cause locks.
    - *Prevention*: Use SQLAlchemy or a single persistent connection / background task thread.
- **Balance Calculation Errors**: Total asset value calculation depends on live prices.
    - *Prevention*: Fetch latest price for ALL holdings during balance snapshots.
- **Agent Loop Deadlock**: If the agent crashes, the bot must be restartable.
    - *Prevention*: Use a status flag in SQLite and robust `try-except` blocks.
- **Floating Point Errors**: Trading amounts require precise decimal handling.
    - *Prevention*: Use Python's `decimal` library for financial calculations.

## Confidence
- High: These are standard engineering challenges for trading bots.
