"""
Member（会员）模块

提供数据校验和序列化功能。
"""


def validate_member_create(data):
    """校验创建会员参数"""
    errors = []
    
    if not data.get('name'):
        errors.append('姓名不能为空')
    elif len(data.get('name', '')) > 50:
        errors.append('姓名不能超过50个字符')
    
    if not data.get('phone'):
        errors.append('手机号不能为空')
    elif len(data.get('phone', '')) > 20:
        errors.append('手机号不能超过20个字符')
    
    level = data.get('level')
    if level and level not in ['普通会员', '银卡会员', '金卡会员', '钻石会员']:
        errors.append('会员等级无效')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'name': data.get('name', '').strip(),
        'phone': data.get('phone', '').strip(),
        'level': data.get('level', '普通会员'),
        'gender': data.get('gender', '').strip() or None,
    }
    return True, cleaned


def to_member_dict(member):
    """序列化会员对象为字典"""
    if isinstance(member, dict):
        return member
    if hasattr(member, 'to_dict'):
        return member.to_dict()
    return dict(member)
