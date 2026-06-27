"""
Inventory（库存）模块

提供剧本/道具库存的数据访问层封装。
"""

from app.models import Inventory
from app.extensions import db


class InventoryRepository:
    """库存数据访问层"""

    @staticmethod
    def list_all():
        """获取所有库存"""
        return Inventory.query.order_by(Inventory.created_at.desc()).all()

    @staticmethod
    def get_by_id(inventory_id):
        """根据ID获取库存"""
        return Inventory.query.get(inventory_id)

    @staticmethod
    def get_by_script(script_id):
        """根据剧本获取库存"""
        return Inventory.query.filter_by(script_id=script_id).all()

    @staticmethod
    def get_by_status(status):
        """根据状态获取库存"""
        return Inventory.query.filter_by(status=status).order_by(Inventory.created_at.desc()).all()

    @staticmethod
    def create(script_id, item_name, quantity=1, status='正常'):
        """创建库存"""
        item = Inventory(
            script_id=script_id,
            item_name=item_name,
            quantity=quantity,
            status=status
        )
        db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def update(inventory_id, **kwargs):
        """更新库存"""
        item = Inventory.query.get(inventory_id)
        if not item:
            return None
        for key, value in kwargs.items():
            if hasattr(item, key):
                setattr(item, key, value)
        db.session.commit()
        return item

    @staticmethod
    def adjust_quantity(inventory_id, change):
        """调整数量"""
        item = Inventory.query.get(inventory_id)
        if not item:
            return None
        item.quantity += change
        if item.quantity < 0:
            item.quantity = 0
        db.session.commit()
        return item

    @staticmethod
    def delete(inventory_id):
        """删除库存"""
        item = Inventory.query.get(inventory_id)
        if not item:
            return False
        db.session.delete(item)
        db.session.commit()
        return True
