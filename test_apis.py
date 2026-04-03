from trader import trader
from ai import ai_engine
import json

def test_binance():
    print("--- Testing Binance API ---")
    balance = trader.get_balance()
    print(f"Balance: {json.dumps(balance, indent=2)}")
    
    # Try fetching price for BTC/USDT
    price = trader.get_price('BTC/USDT')
    print(f"BTC/USDT Price: {price}")
    print("Binance Test Complete\n")

def test_gemini():
    print("--- Testing Gemini AI ---")
    mock_data = {
        "price": 65000,
        "24h_change": "+2.5%",
        "volume": "1.2B"
    }
    decision = ai_engine.analyze_market('BTC/USDT', mock_data)
    print(f"AI Decision: {json.dumps(decision, indent=2)}")
    print("Gemini Test Complete\n")

if __name__ == "__main__":
    test_binance()
    test_gemini()
