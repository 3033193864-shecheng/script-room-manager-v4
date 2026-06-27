"""
Host（DM/主持人）模块

提供数据校验和序列化功能。
"""


def validate_host_create(data):
    """
    校验创建主持人参数
    
    Args:
        data: 包含主持人信息的字典
        
    Returns:
        tuple: (校验是否通过, 错误信息或清洗后的数据)
    """
    errors = []
    
    # 必填字段校验
    if not data.get('name'):
        errors.append('姓名不能为空')
    elif len(data.get('name', '')) > 50:
        errors.append('姓名不能超过50个字符')
    
    # 可选字段校验
    phone = data.get('phone')
    if phone and len(phone) > 20:
        errors.append('手机号不能超过20个字符')
    
    skill_tags = data.get('skill_tags')
    if skill_tags and len(skill_tags) > 200:
        errors.append('擅长标签不能超过200个字符')
    
    if errors:
        return False, '; '.join(errors)
    
    # 清洗数据
    cleaned = {
        'name': data.get('name', '').strip(),
        'phone': data.get('phone', '').strip() or None,
        'skill_tags': data.get('skill_tags', '').strip() or None,
    }
    
    return True, cleaned


def validate_host_update(data):
    """
    校验更新主持人参数
    
    Args:
        data: 包含主持人信息的字典
        
    Returns:
        tuple: (校验是否通过, 错误信息或清洗后的数据)
    """
    errors = []
    
    # 可选字段校验
    name = data.get('name')
    if name is not None:
        if not name.strip():
            errors.append('姓名不能为空')
        elif len(name) > 50:
            errors.append('姓名不能超过50个字符')
    
    phone = data.get('phone')
    if phone is not None and len(phone) > 20:
        errors.append('手机号不能超过20个字符')
    
    skill_tags = data.get('skill_tags')
    if skill_tags is not None and len(skill_tags) > 200:
        errors.append('擅长标签不能超过200个字符')
    
    status = data.get('status')
    if status and status not in ['在岗', '休息', '离职']:
        errors.append('状态值无效')
    
    if errors:
        return False, '; '.join(errors)
    
    # 清洗数据
    cleaned = {}
    if name is not None:
        cleaned['name'] = name.strip()
    if phone is not None:
        cleaned['phone'] = phone.strip() or None
    if skill_tags is not None:
        cleaned['skill_tags'] = skill_tags.strip() or None
    if status:
        cleaned['status'] = status
    
    return True, cleaned


def to_host_dict(host):
    """
    序列化主持人对象为字典
    
    Args:
        host: Host 模型对象或字典
        
    Returns:
        dict: 主持人字典
    """
    if isinstance(host, dict):
        return host
    if hasattr(host, 'to_dict'):
        return host.to_dict()
    return dict(host)
