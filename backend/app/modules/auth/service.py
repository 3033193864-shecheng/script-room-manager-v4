"""
Auth（认证）模块

提供用户认证的业务逻辑层封装。
"""

from app.modules.auth.repository import AuthRepository
from app.common.exceptions import ValidationError


class AuthService:
    """认证服务层"""

    @staticmethod
    def login(username, password):
        """
        用户登录
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            dict: 用户信息
            
        Raises:
            ValidationError: 登录失败
        """
        if not username or not username.strip():
            raise ValidationError('用户名不能为空')
        if not password:
            raise ValidationError('密码不能为空')
        
        user = AuthRepository.verify_login(username.strip(), password)
        if not user:
            raise ValidationError('用户名或密码错误')
        
        return user

    @staticmethod
    def get_user_info(username):
        """
        获取用户信息
        
        Args:
            username: 用户名
            
        Returns:
            dict: 用户信息
        """
        user = AuthRepository.get_user_by_username(username)
        if not user:
            raise ValidationError('用户不存在')
        return user

    @staticmethod
    def validate_session(session_data):
        """
        验证会话是否有效
        
        Args:
            session_data: Session 中存储的用户数据
            
        Returns:
            bool
        """
        return session_data is not None
