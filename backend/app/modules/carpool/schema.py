"""
Carpool（拼车）模块

提供数据校验和序列化功能。
"""


def validate_carpool_create(data):
    """校验创建拼车参数"""
    errors = []
    
    if not data.get('session_id'):
        errors.append('场次ID不能为空')
    if not data.get('leader_name'):
        errors.append('队长姓名不能为空')
    
    target_num = data.get('target_num', 6)
    try:
        target_num = int(target_num)
        if target_num < 2:
            errors.append('目标人数必须大于等于2')
    except (ValueError, TypeError):
        errors.append('目标人数必须是整数')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'session_id': data.get('session_id'),
        'leader_name': data.get('leader_name', '').strip(),
        'target_num': target_num,
    }
    return True, cleaned


def validate_join_team(data):
    """校验加入拼车参数"""
    errors = []
    
    if not data.get('player_name'):
        errors.append('姓名不能为空')
    if not data.get('phone'):
        errors.append('手机号不能为空')
    
    join_num = data.get('join_num', 1)
    try:
        join_num = int(join_num)
        if join_num < 1:
            errors.append('加入人数必须大于0')
    except (ValueError, TypeError):
        errors.append('加入人数必须是整数')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'player_name': data.get('player_name', '').strip(),
        'phone': data.get('phone', '').strip(),
        'join_num': join_num,
    }
    return True, cleaned


def to_team_dict(team):
    """序列化拼车对象为字典"""
    if isinstance(team, dict):
        return team
    if hasattr(team, 'to_dict'):
        return team.to_dict()
    return dict(team)
