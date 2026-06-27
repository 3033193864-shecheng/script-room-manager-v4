"""
Room（房间）模块

提供数据校验和序列化功能。
"""


def validate_room_create(data):
    """
    校验创建房间参数
    
    Args:
        data: 包含房间信息的字典
        
    Returns:
        tuple: (校验是否通过, 错误信息或清洗后的数据)
    """
    errors = []
    
    # 必填字段校验
    if not data.get('name'):
        errors.append('房间名不能为空')
    elif len(data.get('name', '')) > 50:
        errors.append('房间名不能超过50个字符')
    
    # 可选字段校验
    room_type = data.get('room_type')
    if room_type and room_type not in ['剧本杀', '密室', '桌游', '其他']:
        errors.append('房间类型无效')
    
    capacity = data.get('capacity')
    if capacity is not None:
        try:
            capacity = int(capacity)
            if capacity < 1:
                errors.append('容纳人数必须大于0')
        except (ValueError, TypeError):
            errors.append('容纳人数必须是整数')
    
    if errors:
        return False, '; '.join(errors)
    
    # 清洗数据
    cleaned = {
        'name': data.get('name', '').strip(),
        'room_type': data.get('room_type', '剧本杀'),
        'capacity': int(capacity) if capacity else 6,
    }
    
    return True, cleaned


def validate_room_update(data):
    """
    校验更新房间参数
    
    Args:
        data: 包含房间信息的字典
        
    Returns:
        tuple: (校验是否通过, 错误信息或清洗后的数据)
    """
    errors = []
    
    name = data.get('name')
    if name is not None:
        if not name.strip():
            errors.append('房间名不能为空')
        elif len(name) > 50:
            errors.append('房间名不能超过50个字符')
    
    room_type = data.get('room_type')
    if room_type and room_type not in ['剧本杀', '密室', '桌游', '其他']:
        errors.append('房间类型无效')
    
    capacity = data.get('capacity')
    if capacity is not None:
        try:
            capacity = int(capacity)
            if capacity < 1:
                errors.append('容纳人数必须大于0')
        except (ValueError, TypeError):
            errors.append('容纳人数必须是整数')
    
    status = data.get('status')
    if status and status not in ['可用', '维护中']:
        errors.append('状态值无效')
    
    if errors:
        return False, '; '.join(errors)
    
    # 清洗数据
    cleaned = {}
    if name is not None:
        cleaned['name'] = name.strip()
    if room_type is not None:
        cleaned['room_type'] = room_type
    if capacity is not None:
        cleaned['capacity'] = int(capacity)
    if status:
        cleaned['status'] = status
    
    return True, cleaned


def to_room_dict(room):
    """
    序列化房间对象为字典
    
    Args:
        room: Room 模型对象或字典
        
    Returns:
        dict: 房间字典
    """
    if isinstance(room, dict):
        return room
    if hasattr(room, 'to_dict'):
        return room.to_dict()
    return dict(room)
