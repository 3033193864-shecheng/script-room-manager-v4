"""库存模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Inventory(BaseMixin, db.Model):
    """剧本/道具库存"""
    __tablename__ = 'inventory'

    script_id = db.Column(db.Integer, db.ForeignKey('script.id'), comment='剧本ID')
    item_name = db.Column(db.String(100), comment='道具名称')
    quantity = db.Column(db.Integer, default=1, comment='数量')
    status = db.Column(db.String(20), default='正常', comment='状态:正常/损坏/缺失')

    def __repr__(self):
        return f'<Inventory {self.item_name}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        外键字段返回关联对象的名称
        
        Returns:
            dict: 库存信息字典
        """
        script_title = None
        if self.script:
            script_title = self.script.title
        
        return {
            'id': self.id,
            'script_id': self.script_id,
            'script_title': script_title,  # 返回剧本名称
            'item_name': self.item_name,
            'quantity': self.quantity,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
