"""
Settlement（结算）模块

提供数据校验和序列化功能。
"""


def validate_settlement_create(data):
    """校验创建结算参数"""
    errors = []
    
    if not data.get('session_id'):
        errors.append('场次ID不能为空')
    
    total_amount = data.get('total_amount', 0)
    try:
        total_amount = float(total_amount)
        if total_amount < 0:
            errors.append('总金额不能为负')
    except (ValueError, TypeError):
        errors.append('总金额必须是数字')
    
    discount = data.get('discount', 0)
    try:
        discount = float(discount)
        if discount < 0:
            errors.append('折扣不能为负')
        if discount > total_amount:
            errors.append('折扣不能大于总金额')
    except (ValueError, TypeError):
        errors.append('折扣必须是数字')
    
    pay_method = data.get('pay_method')
    if pay_method and pay_method not in ['现金', '微信', '支付宝', '会员余额']:
        errors.append('支付方式无效')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'session_id': data.get('session_id'),
        'total_amount': total_amount,
        'discount': discount,
        'pay_method': pay_method or '现金',
        'note': data.get('note', '').strip() or None,
        'member_id': data.get('member_id'),
    }
    return True, cleaned


def to_settlement_dict(settlement):
    """序列化结算对象为字典"""
    if isinstance(settlement, dict):
        return settlement
    if hasattr(settlement, 'to_dict'):
        return settlement.to_dict()
    return dict(settlement)
