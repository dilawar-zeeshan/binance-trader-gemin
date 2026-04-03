# RESEARCH: Features

## Summary
The features focus on safety, visibility, and control for a low-frequency trading agent.

## Table Stakes (Must-Have)
- **Secure Authentication**: Single-admin login to prevent unauthorized access.
- **Real-time Status**: Dashboard showing if the agent is RUNNING, PAUSED, or has errors.
- **Trade Visibility**: Detailed history of every buy/sell order with P/L.
- **AI Transparency**: Log of what Gemini saw and what it decided (Reasoning).
- **Manual Override**: Ability to stop the bot and close all positions instantly.
- **Safety Guards**: Hard limits on trade frequency (max 2/day) and balance usage (20-30%).

## Differentiators
- **Dry-Run Mode**: Test the agent without spending real money.
- **Premium UI**: Sleek, dark-mode dashboard with clear visual indicators for profit/loss.
- **Mobile-Friendly**: Responsive design for checking status on the go.

## Anti-Features (Will NOT Build)
- **High-Frequency Trading**: Not suitable for Flask/PythonAnywhere due to latency.
- **Leverage/Margin**: Increases risk beyond the "safe" goal.
- **Multi-user Support**: Adds unnecessary complexity for a personal tool.

## Confidence
- High: The requested features align perfectly with the "safe, low-frequency" goal.
