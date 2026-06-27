"""
Inventory（库存）模块

提供库存的控制层封装。
"""

from flask import request
from app.modules.inventory.service import InventoryService


class InventoryController:
    """库存控制器"""

    @staticmethod
    def get_all():
        """获取所有库存"""
        return InventoryService.get_all_items()

    @staticmethod
    def get_one(inventory_id):
        """获取单个库存"""
        return InventoryService.get_item_by_id(inventory_id)

    @staticmethod
    def get_by_script():
        """获取剧本库存"""
        script_id = request.args.get('script_id', type=int)
        if script_id:
            return InventoryService.get_items_by_script(script_id)
        return []

    @staticmethod
    def get_damaged():
        """获取损坏库存"""
        return InventoryService.get_damaged_items()

    @staticmethod
    def create():
        """创建库存"""
        return InventoryService.create_item(
            script_id=request.form.get('script_id', type=int),
            item_name=request.form.get('item_name', '').strip(),
            quantity=request.form.get('quantity', type=int, default=1)
        )

    @staticmethod
    def update(inventory_id):
        """更新库存"""
        kwargs = {}
        
        item_name = request.form.get('item_name')
        if item_name:
            kwargs['item_name'] = item_name.strip()
        
        quantity = request.form.get('quantity', type=int)
        if quantity is not None:
            kwargs['quantity'] = quantity
        
        status = request.form.get('status')
        if status:
            kwargs['status'] = status
        
        return InventoryService.update_item(inventory_id, **kwargs)

    @staticmethod
    def adjust_quantity(inventory_id):
        """调整数量"""
        change = request.form.get('change', type=int, default=0)
        return InventoryService.adjust_quantity(inventory_id, change)

    @staticmethod
    def delete(inventory_id):
        """删除库存"""
        InventoryService.delete_item(inventory_id)
