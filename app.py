import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from flask import Flask, redirect, url_for
from config import Config
from auth import auth_bp

app = Flask(__name__)
app.config.from_object(Config)

# Register Blueprints
app.register_blueprint(auth_bp)

from flask import Blueprint, render_template, session, request, redirect, url_for, flash
from supabase_client import supabase
from trader import trader
from auth import login_required
import json

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@login_required
def home():
    user_id = session.get('user_id')
    balance = trader.get_balance()
    
    res = supabase.table('settings').select('value').eq('key', 'agent_status').limit(1).execute()
    agent_status = res.data[0]['value'] if res.data else {"is_active": False}
    
    trades_res = supabase.table('trades').select('*').eq('user_id', user_id).order('timestamp', desc=True).limit(5).execute()
    recent_trades = trades_res.data
    
    return render_template('dashboard.html', 
                           balance=balance, 
                           agent_status=agent_status, 
                           recent_trades=recent_trades)

@dashboard_bp.route('/agent/toggle', methods=['POST'])
@login_required
def toggle_agent():
    res = supabase.table('settings').select('value').eq('key', 'agent_status').single().execute()
    current_status = res.data['value'] if res.data else {"is_active": False}
    new_status = {"is_active": not current_status.get('is_active', False)}
    
    supabase.table('settings').update({"value": new_status}).eq('key', 'agent_status').execute()
    flash(f"Agent {'started' if new_status['is_active'] else 'paused'}.", "success")
    return redirect(url_for('dashboard.home'))

@dashboard_bp.route('/trade/manual', methods=['POST'])
@login_required
def manual_trade():
    user_id = session.get('user_id')
    symbol = request.form.get('symbol')
    side = request.form.get('side')
    amount_usdt = float(request.form.get('amount'))
    
    # Execute trade (Real trade if not dry_run)
    res = trader.execute_trade(symbol, side, amount_usdt, dry_run=False)
    
    if isinstance(res, dict) and res.get('status') == 'success':
        # Log to Supabase
        price = trader.get_price(symbol)
        trade_data = {
            "user_id": user_id,
            "symbol": symbol,
            "side": side,
            "amount": amount_usdt / price,
            "price": price,
            "status": "COMPLETED",
        }
        supabase.table('trades').insert(trade_data).execute()
        flash(f"Manual {side} order for {symbol} successful!", "success")
    else:
        flash(f"Trade failed: {res}", "danger")
        
    return redirect(url_for('dashboard.home'))

@dashboard_bp.route('/emergency/close-all', methods=['POST'])
@login_required
def close_all():
    results = trader.close_all_positions()
    flash("Emergency liquidation triggered. Check logs for details.", "warning")
    return redirect(url_for('dashboard.home'))

@app.route('/trades')
@login_required
def trades():
    user_id = session.get('user_id')
    res = supabase.table('trades').select('*').eq('user_id', user_id).order('timestamp', desc=True).execute()
    return render_template('trades.html', trades=res.data)

@app.route('/decisions')
@login_required
def decisions():
    user_id = session.get('user_id')
    res = supabase.table('decisions').select('*').eq('user_id', user_id).order('timestamp', desc=True).execute()
    return render_template('decisions.html', decisions=res.data)

app.register_blueprint(dashboard_bp)

if __name__ == '__main__':
    from bot import start_bot_thread
    start_bot_thread()
    app.run(debug=True)
