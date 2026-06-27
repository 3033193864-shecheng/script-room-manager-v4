"""
Auth（认证）模块

提供数据校验和序列化功能。
"""


def validate_login(data):
    """
    校验登录参数
    
    Args:
        data: 包含登录信息的字典
        
    Returns:
        tuple: (校验是否通过, 错误信息或清洗后的数据)
    """
    errors = []
    
    username = data.get('username', '').strip()
    password = data.get('password', '')
    
    if not username:
        errors.append('用户名不能为空')
    if not password:
        errors.append('密码不能为空')
    
    if errors:
        return False, '; '.join(errors)
    
    return True, {
        'username': username,
        'password': password
    }


def to_user_dict(user):
    """
    序列化用户对象为字典
    
    Args:
        user: 用户字典
        
    Returns:
        dict: 用户信息（不含敏感信息）
    """
    if not user:
        return None
    
    return {
        'username': user.get('username'),
        'role': user.get('role', 'user')
    }
