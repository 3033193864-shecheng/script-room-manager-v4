"""
Inventory（库存）模块

提供剧本/道具库存的业务逻辑层封装。
"""

from app.modules.inventory.repository import InventoryRepository
from app.common.exceptions import NotFoundError, ValidationError


class InventoryService:
    """库存服务层"""

    @staticmethod
    def get_all_items():
        """获取所有库存"""
        items = InventoryRepository.list_all()
        return [i.to_dict() for i in items]

    @staticmethod
    def get_item_by_id(inventory_id):
        """获取单个库存"""
        item = InventoryRepository.get_by_id(inventory_id)
        if not item:
            raise NotFoundError('库存记录不存在')
        return item.to_dict()

    @staticmethod
    def get_items_by_script(script_id):
        """获取剧本的库存"""
        items = InventoryRepository.get_by_script(script_id)
        return [i.to_dict() for i in items]

    @staticmethod
    def get_damaged_items():
        """获取损坏/缺失的库存"""
        items = InventoryRepository.get_by_status('损坏')
        items += InventoryRepository.get_by_status('缺失')
        return [i.to_dict() for i in items]

    @staticmethod
    def create_item(script_id, item_name, quantity=1):
        """创建库存"""
        if not script_id:
            raise ValidationError('剧本ID不能为空')
        if not item_name or not item_name.strip():
            raise ValidationError('道具名称不能为空')
        if quantity < 0:
            raise ValidationError('数量不能为负')
        
        item = InventoryRepository.create(
            script_id=script_id,
            item_name=item_name.strip(),
            quantity=quantity
        )
        return item.to_dict()

    @staticmethod
    def update_item(inventory_id, **kwargs):
        """更新库存"""
        item = InventoryRepository.update(inventory_id, **kwargs)
        if not item:
            raise NotFoundError('库存记录不存在')
        return item.to_dict()

    @staticmethod
    def adjust_quantity(inventory_id, change):
        """调整数量"""
        item = InventoryRepository.adjust_quantity(inventory_id, change)
        if not item:
            raise NotFoundError('库存记录不存在')
        return item.to_dict()

    @staticmethod
    def delete_item(inventory_id):
        """删除库存"""
        success = InventoryRepository.delete(inventory_id)
        if not success:
            raise NotFoundError('库存记录不存在')
