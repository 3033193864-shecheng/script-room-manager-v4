"""
Inventory（库存）模块

提供数据校验和序列化功能。
"""


def validate_inventory_create(data):
    """校验创建库存参数"""
    errors = []
    
    if not data.get('script_id'):
        errors.append('剧本ID不能为空')
    if not data.get('item_name'):
        errors.append('道具名称不能为空')
    
    quantity = data.get('quantity', 1)
    try:
        quantity = int(quantity)
        if quantity < 0:
            errors.append('数量不能为负')
    except (ValueError, TypeError):
        errors.append('数量必须是整数')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'script_id': data.get('script_id'),
        'item_name': data.get('item_name', '').strip(),
        'quantity': quantity,
    }
    return True, cleaned


def to_inventory_dict(item):
    """序列化库存对象为字典"""
    if isinstance(item, dict):
        return item
    if hasattr(item, 'to_dict'):
        return item.to_dict()
    return dict(item)
