"""
Auth（认证）模块

提供用户认证的数据访问层封装（简化版）。
"""

# 注意：当前 auth 模块为简化版，仅支持固定账号验证
# 如需完整用户管理，可扩展 User 模型


class AuthRepository:
    """认证数据访问层（简化版）"""

    # 默认管理员账号配置
    DEFAULT_ADMIN = {
        'username': 'admin',
        'password': 'admin123'
    }

    @staticmethod
    def verify_login(username, password):
        """
        验证登录凭证
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            dict or None: 验证成功返回用户信息，失败返回None
        """
        if (username == AuthRepository.DEFAULT_ADMIN['username'] 
                and password == AuthRepository.DEFAULT_ADMIN['password']):
            return {
                'username': username,
                'role': 'admin'
            }
        return None

    @staticmethod
    def get_user_by_username(username):
        """
        根据用户名获取用户信息
        
        Args:
            username: 用户名
            
        Returns:
            dict or None
        """
        if username == AuthRepository.DEFAULT_ADMIN['username']:
            return {
                'username': username,
                'role': 'admin'
            }
        return None
