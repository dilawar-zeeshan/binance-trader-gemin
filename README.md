# AI-Assisted Crypto Trader

A safe, low-frequency crypto trading system using Binance API and Gemini AI, with a Supabase backend and Flask dashboard.

## Setup Instructions

### 1. Environment Requirements
- Python 3.10+
- Binance Account (API Key + Secret)
- Google Gemini API Key
- Supabase Project (URL + Service Key)

### 2. Local Installation
1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`.
3. Activate the venv:
   - Windows: `.\venv\Scripts\activate`
   - Linux: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`.
5. Copy `.env.template` to `.env` and fill in your credentials.

### 3. Database Setup (Supabase)
1. Go to your Supabase Project -> SQL Editor.
2. Run the code from [supabase_setup.sql](supabase_setup.sql).
3. Enable Email/Password Auth in Supabase dashboard.
4. Create an admin user.

### 4. Running the Application
- **Web Dashboard**: `python app.py`
- **Trading Bot**: `python bot.py` (Runs in a separate terminal)

### 5. Deployment (PythonAnywhere)
1. Upload all files to PythonAnywhere.
2. Configure a Web App with the following:
   - Python Version: 3.10
   - Source Code Path: `/home/yourusername/project`
   - Virtualenv Path: `/home/yourusername/venv`
3. Update the [wsgi.py](wsgi.py) file with your paths.
4. Set up a **Scheduled Task** to run `python bot.py` or use a custom script to trigger daily trades.

## Safety Features
- **Max Trades**: 2 per day.
- **Balance Cap**: 25% per trade.
- **Confidence**: Minimum 0.6 required from AI.
- **Emergency**: "Close All Positions" button on dashboard.

## License
MIT
