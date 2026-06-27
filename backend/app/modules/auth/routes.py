"""认证登录 - 路由层（简化版，仅演示）"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session

auth_bp = Blueprint('auth', __name__, template_folder='../../templates/auth')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """登录"""
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        # 简化：固定账号 admin/admin123
        if username == 'admin' and password == 'admin123':
            session['user'] = username
            flash('登录成功！')
            return redirect(url_for('index'))
        else:
            flash('用户名或密码错误')
    return render_template('auth/login.html')


@auth_bp.route('/logout')
def logout():
    """退出"""
    session.pop('user', None)
    flash('已退出')
    return redirect(url_for('auth.login'))
