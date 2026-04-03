import time
import json
from datetime import datetime, timedelta
from trader import trader
from ai import ai_engine
from supabase_client import supabase

class TradingBot:
    def __init__(self, symbols=['BTC/USDT', 'ETH/USDT']):
        self.symbols = symbols
        self.interval = 12 * 60 * 60 # 12 hours in seconds
        self.confidence_threshold = 0.6
        self.balance_usage_ratio = 0.25 # 25% balance per trade
        self.stop_loss = 0.03 # 3%
        self.take_profit = 0.02 # 2%

    def check_is_active(self):
        """Check if agent is active in Supabase settings."""
        try:
            res = supabase.table('settings').select('value').eq('key', 'agent_status').single().execute()
            return res.data['value'].get('is_active', False) if res.data else False
        except:
            return False

    def get_recent_trades_count(self):
        """Count trades in the last 24 hours."""
        yesterday = (datetime.now() - timedelta(days=1)).isoformat()
        res = supabase.table('trades').select('id').gt('timestamp', yesterday).execute()
        return len(res.data) if res.data else 0

    def run_once(self):
        """Execute one analysis and trade loop."""
        if not self.check_is_active():
            print("Agent is PAUSED. Skipping...")
            return

        if self.get_recent_trades_count() >= 2:
            print("Daily trade limit reached (2/day). Skipping...")
            return

        for symbol in self.symbols:
            # 1. Gather Market Data
            price = trader.get_price(symbol)
            if isinstance(price, str): continue
            
            market_data = {
                "price": price,
                "timestamp": datetime.now().isoformat()
            }
            
            # 2. Get AI Decision
            decision = ai_engine.analyze_market(symbol, market_data)
            
            # 3. Log Decision
            supabase.table('decisions').insert({
                "symbol": symbol,
                "action": decision['action'],
                "confidence": decision['confidence'],
                "reason": decision['reason'],
                "input_data": market_data,
                "output_json": decision
            }).execute()

            # 4. Evaluate and Execute
            if decision['action'] != 'HOLD' and decision['confidence'] >= self.confidence_threshold:
                balance = trader.get_balance()
                if isinstance(balance, str): continue
                
                amount_usdt = balance['total_usdt'] * self.balance_usage_ratio
                
                print(f"Executing {decision['action']} for {symbol} with confidence {decision['confidence']}")
                res = trader.execute_trade(symbol, decision['action'], amount_usdt, dry_run=False)
                
                if isinstance(res, dict) and res.get('status') == 'success':
                    # Log Trade
                    supabase.table('trades').insert({
                        "symbol": symbol,
                        "side": decision['action'],
                        "amount": amount_usdt / price,
                        "price": price,
                        "status": "COMPLETED"
                    }).execute()
            else:
                print(f"Holding {symbol}. Confidence: {decision['confidence']}")

    def start(self):
        """Start the background loop."""
        print("Trading Bot Started...")
        while True:
            try:
                self.run_once()
            except Exception as e:
                print(f"Bot Loop Error: {str(e)}")
            
            time.sleep(self.interval)

import threading

def start_bot_thread():
    """Wrapper to run the bot in a background thread."""
    bot = TradingBot()
    thread = threading.Thread(target=bot.start, daemon=True)
    thread.start()
    return thread

if __name__ == "__main__":
    bot = TradingBot()
    bot.start()
