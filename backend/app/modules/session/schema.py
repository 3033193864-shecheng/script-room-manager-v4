"""
Session（场次）模块

提供数据校验和序列化功能。
"""


def validate_session_create(data):
    """校验创建场次参数"""
    errors = []
    
    if not data.get('script_id'):
        errors.append('剧本ID不能为空')
    if not data.get('room_id'):
        errors.append('房间ID不能为空')
    if not data.get('host_id'):
        errors.append('主持人ID不能为空')
    
    status = data.get('status')
    if status and status not in ['待开场', '进行中', '已结束']:
        errors.append('状态值无效')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'script_id': data.get('script_id'),
        'room_id': data.get('room_id'),
        'host_id': data.get('host_id'),
        'start_time': data.get('start_time'),
        'status': data.get('status', '待开场'),
    }
    return True, cleaned


def to_session_dict(session):
    """序列化场次对象为字典"""
    if isinstance(session, dict):
        return session
    if hasattr(session, 'to_dict'):
        return session.to_dict()
    return dict(session)
