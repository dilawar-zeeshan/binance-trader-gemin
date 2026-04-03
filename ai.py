import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
import google.generativeai as genai
import json
from config import config

class AIEngine:
    def __init__(self):
        genai.configure(api_key=config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def analyze_market(self, symbol, market_data):
        """
        Produce a trading decision based on market data.
        market_data: dict with price, 24h change, trend info, etc.
        """
        prompt = f"""
        Analyze the following market data for {symbol} and provide a trading decision.
        Data: {json.dumps(market_data)}

        Return ONLY a JSON object in the following format:
        {{
            "action": "BUY" | "SELL" | "HOLD",
            "symbol": "{symbol}",
            "confidence": 0.0 - 1.0,
            "reason": "Short explanation of the decision"
        }}
        """
        
        try:
            response = self.model.generate_content(prompt)
            # Find JSON in response text (Gemini sometimes adds markdown tags)
            text = response.text.strip()
            if "```json" in text:
                text = text.split("```json")[-1].split("```")[0].strip()
            elif "```" in text:
                text = text.split("```")[-1].split("```")[0].strip()
                
            return json.loads(text)
        except Exception as e:
            return {"action": "HOLD", "symbol": symbol, "confidence": 0, "reason": f"AI Error: {str(e)}"}

ai_engine = AIEngine()
