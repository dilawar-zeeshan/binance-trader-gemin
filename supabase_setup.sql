-- Create Tables for AI Crypto Trader

-- 1. Trades Table
CREATE TABLE trades (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES auth.users(id),
    symbol TEXT NOT NULL,
    side TEXT NOT NULL CHECK (side IN ('BUY', 'SELL')),
    amount DECIMAL NOT NULL,
    price DECIMAL NOT NULL,
    profit_loss DECIMAL,
    status TEXT DEFAULT 'COMPLETED',
    timestamp TIMESTAMPTZ DEFAULT NOW()
);

-- 2. Decisions Table
CREATE TABLE decisions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES auth.users(id),
    symbol TEXT NOT NULL,
    action TEXT NOT NULL,
    confidence DECIMAL NOT NULL,
    reason TEXT,
    input_data JSONB,
    output_json JSONB,
    timestamp TIMESTAMPTZ DEFAULT NOW()
);

-- 3. Settings Table
CREATE TABLE settings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    key TEXT UNIQUE NOT NULL,
    value JSONB NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 4. Initial Settings
INSERT INTO settings (key, value) VALUES 
('agent_status', '{"is_active": false}'),
('trading_config', '{"max_trades_per_day": 2, "confidence_threshold": 0.6}'),
('secrets', '{"BINANCE_API_KEY": "", "BINANCE_SECRET": "", "GEMINI_API_KEY": ""}');

-- Enable Row Level Security (RLS)
ALTER TABLE trades ENABLE ROW LEVEL SECURITY;
ALTER TABLE decisions ENABLE ROW LEVEL SECURITY;
ALTER TABLE settings ENABLE ROW LEVEL SECURITY;

-- Create Policies (Simple version: allow auth users to do everything)
CREATE POLICY "Allow all to authenticated" ON trades FOR ALL TO authenticated USING (auth.uid() = user_id);
CREATE POLICY "Allow all to authenticated" ON decisions FOR ALL TO authenticated USING (auth.uid() = user_id);
CREATE POLICY "Allow read to authenticated" ON settings FOR SELECT TO authenticated USING (true);
