"""
Script（剧本）模块

提供数据校验和序列化功能。
"""


def validate_script_create(data):
    """校验创建剧本参数"""
    errors = []
    
    if not data.get('title'):
        errors.append('剧本名不能为空')
    elif len(data.get('title', '')) > 100:
        errors.append('剧本名不能超过100个字符')
    
    duration = data.get('duration')
    if duration is not None:
        try:
            duration = int(duration)
            if duration < 0:
                errors.append('时长不能为负数')
        except (ValueError, TypeError):
            errors.append('时长必须是整数')
    
    price = data.get('price')
    if price is not None:
        try:
            price = float(price)
            if price < 0:
                errors.append('价格不能为负数')
        except (ValueError, TypeError):
            errors.append('价格必须是数字')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'title': data.get('title', '').strip(),
        'script_type': data.get('script_type', '').strip() or None,
        'player_count': data.get('player_count', '').strip() or None,
        'difficulty': data.get('difficulty', '').strip() or None,
        'duration': int(duration) if duration else None,
        'price': float(price) if price else 0,
    }
    return True, cleaned


def to_script_dict(script):
    """序列化剧本对象为字典"""
    if isinstance(script, dict):
        return script
    if hasattr(script, 'to_dict'):
        return script.to_dict()
    return dict(script)
