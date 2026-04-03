import ccxt
from config import config

class Trader:
    def __init__(self):
        self.exchange = ccxt.binance({'enableRateLimit': True})

    def _ensure_keys(self):
        """Inject keys if they are missing or outdated."""
        if not self.exchange.apiKey:
            self.exchange.apiKey = config.BINANCE_API_KEY
            self.exchange.secret = config.BINANCE_SECRET

    def get_balance(self):
        """Fetch current holdings and calculate total portfolio value in USDT."""
        try:
            self._ensure_keys()
            if not self.exchange.apiKey:
                return {"total_usdt": 0, "assets": {}, "error": "Missing Binance API Key in Supabase"}
                
            balance = self.exchange.fetch_balance()
            total_usdt = balance.get('total', {}).get('USDT', 0)
            
            # Calculate value of other assets
            other_assets_value = 0
            assets = {}
            
            for asset, amt in balance.get('total', {}).items():
                if amt > 0 and asset != 'USDT':
                    try:
                        price = self.get_price(f"{asset}/USDT")
                        if not isinstance(price, str):
                            val = amt * price
                            other_assets_value += val
                            assets[asset] = {"amount": amt, "value_usdt": val}
                    except:
                        continue # Skip assets without USDT pair
            
            holdings = {
                'usdt_balance': total_usdt,
                'total_usdt': total_usdt + other_assets_value,
                'assets': assets
            }
            # print(f"DEBUG: Fetched Balance - Total: ${holdings['total_usdt']:.2f}")
            return holdings
        except Exception as e:
            print(f"❌ Binance Balance Error: {e}")
            return {"total_usdt": 0, "assets": {}, "error": str(e)}

    def get_price(self, symbol):
        """Fetch latest ticker price for a symbol (e.g., BTC/USDT)."""
        try:
            self._ensure_keys()
            ticker = self.exchange.fetch_ticker(symbol)
            return ticker['last']
        except Exception as e:
            return f"Error fetching price for {symbol}: {str(e)}"

    def execute_trade(self, symbol, side, amount_usdt, dry_run=True):
        """Execute a market order based on USDT amount."""
        if dry_run:
            return {"status": "success", "info": "DRY RUN - No trade executed", "order_id": "test_id"}
            
        try:
            self._ensure_keys()
            price = self.get_price(symbol)
            if isinstance(price, str): return price # Error
            
            amount_base = amount_usdt / price
            order = self.exchange.create_market_order(symbol, side.lower(), amount_base)
            return {"status": "success", "info": order, "order_id": order['id']}
        except Exception as e:
            return f"Trade execution failed: {str(e)}"

    def close_all_positions(self):
        """Liquidate all non-USDT assets to USDT."""
        holdings = self.get_balance()
        if isinstance(holdings, str): return holdings
        
        results = []
        for asset, amount in holdings['assets'].items():
            symbol = f"{asset}/USDT"
            try:
                res = self.execute_trade(symbol, 'SELL', amount * self.get_price(symbol), dry_run=False)
                results.append(res)
            except:
                results.append(f"Failed to close {asset}")
        return results

trader = Trader()
