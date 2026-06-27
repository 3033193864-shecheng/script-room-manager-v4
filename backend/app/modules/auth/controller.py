"""
Auth（认证）模块

提供认证的控制层封装。
"""

from flask import request, session
from app.modules.auth.service import AuthService


class AuthController:
    """认证控制器"""

    @staticmethod
    def login():
        """
        处理登录请求
        
        Returns:
            tuple: (是否成功, 用户信息或错误信息)
        """
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        try:
            user = AuthService.login(username, password)
            # 设置 session
            session['user'] = user['username']
            session['role'] = user.get('role', 'user')
            return True, user
        except Exception as e:
            return False, str(e)

    @staticmethod
    def logout():
        """
        处理登出请求
        """
        session.pop('user', None)
        session.pop('role', None)

    @staticmethod
    def is_logged_in():
        """
        检查是否已登录
        
        Returns:
            bool
        """
        return 'user' in session

    @staticmethod
    def get_current_user():
        """
        获取当前登录用户
        
        Returns:
            dict or None
        """
        if 'user' in session:
            return {
                'username': session.get('user'),
                'role': session.get('role', 'user')
            }
        return None
