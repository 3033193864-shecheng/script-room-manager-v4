"""
Booking（预约）模块

提供数据校验和序列化功能。
"""


def validate_booking_create(data):
    """校验创建预约参数"""
    errors = []
    
    if not data.get('session_id'):
        errors.append('场次ID不能为空')
    
    if not data.get('phone'):
        errors.append('手机号不能为空')
    
    player_num = data.get('player_num', 1)
    try:
        player_num = int(player_num)
        if player_num < 1:
            errors.append('预约人数必须大于0')
    except (ValueError, TypeError):
        errors.append('预约人数必须是整数')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'session_id': int(data.get('session_id')),
        'player_name': data.get('player_name', '').strip() or None,
        'phone': data.get('phone', '').strip(),
        'player_num': player_num,
        'member_id': data.get('member_id'),
    }
    return True, cleaned


def to_booking_dict(booking):
    """序列化预约对象为字典"""
    if isinstance(booking, dict):
        return booking
    if hasattr(booking, 'to_dict'):
        return booking.to_dict()
    return dict(booking)
