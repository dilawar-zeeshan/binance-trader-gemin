import os
import warnings
import json
from dotenv import load_dotenv

# CONFIG_VERSION: 1.2 (Robust Fetching)
warnings.filterwarnings("ignore", category=FutureWarning)

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    SUPABASE_URL = os.getenv("VITE_SUPABASE_URL")
    SUPABASE_KEY = os.getenv("VITE_SUPABASE_PUBLISHABLE_KEY")

    _secrets = None

    @classmethod
    def get_secrets(cls):
        """Fetch secrets from Supabase settings table."""
        if cls._secrets is None:
            from supabase_client import supabase
            try:
                res = supabase.table('settings').select('value').eq('key', 'secrets').limit(1).execute()
                if res.data:
                    raw_val = res.data[0]['value']
                    cls._secrets = json.loads(raw_val) if isinstance(raw_val, str) else raw_val
                else:
                    cls._secrets = {}
            except Exception as e:
                cls._secrets = {}
        return cls._secrets

    @property
    def BINANCE_API_KEY(self): return self.get_secrets().get("BINANCE_API_KEY")
    @property
    def BINANCE_SECRET(self): return self.get_secrets().get("BINANCE_SECRET")
    @property
    def GEMINI_API_KEY(self): return self.get_secrets().get("GEMINI_API_KEY")

config = Config()
