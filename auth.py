from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from supabase_client import supabase

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        try:
            res = supabase.auth.sign_in_with_password({"email": email, "password": password})
            if res.user:
                session['user_id'] = res.user.id
                session['email'] = res.user.email
                session['access_token'] = res.session.access_token
                return redirect(url_for('dashboard.home'))
        except Exception as e:
            flash(f"Login failed: {str(e)}", "danger")
            
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    supabase.auth.sign_out()
    session.clear()
    return redirect(url_for('auth.login'))

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function
