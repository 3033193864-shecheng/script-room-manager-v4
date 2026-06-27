"""
Schedule（排班）模块

提供数据校验和序列化功能。
"""


def validate_schedule_create(data):
    """校验创建排班参数"""
    errors = []
    
    if not data.get('host_id'):
        errors.append('DM ID不能为空')
    if not data.get('room_id'):
        errors.append('房间ID不能为空')
    if not data.get('work_date'):
        errors.append('排班日期不能为空')
    
    shift = data.get('shift')
    if shift and shift not in ['早班', '午班', '晚班', '全天']:
        errors.append('班次值无效')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'host_id': data.get('host_id'),
        'room_id': data.get('room_id'),
        'work_date': data.get('work_date'),
        'shift': data.get('shift', '早班'),
    }
    return True, cleaned


def to_schedule_dict(schedule):
    """序列化排班对象为字典"""
    if isinstance(schedule, dict):
        return schedule
    if hasattr(schedule, 'to_dict'):
        return schedule.to_dict()
    return dict(schedule)
