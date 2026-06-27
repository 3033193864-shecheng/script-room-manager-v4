"""
Statistics（统计）模块

提供数据校验和序列化功能。
"""


def validate_date_range(data):
    """校验日期范围参数"""
    errors = []
    
    start_date = data.get('start_date')
    end_date = data.get('end_date')
    
    if start_date and end_date:
        if start_date > end_date:
            errors.append('开始日期不能晚于结束日期')
    
    if errors:
        return False, '; '.join(errors)
    
    return True, {
        'start_date': start_date,
        'end_date': end_date
    }


def to_statistics_dict(stat):
    """序列化统计对象为字典"""
    if isinstance(stat, dict):
        return stat
    if hasattr(stat, 'to_dict'):
        return stat.to_dict()
    return dict(stat)
