"""剧本模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Script(BaseMixin, db.Model):
    """剧本/密室主题"""
    __tablename__ = 'script'

    title = db.Column(db.String(100), nullable=False, comment='剧本名')
    script_type = db.Column(db.String(20), comment='类型:推理/情感/恐怖/密室')
    player_count = db.Column(db.String(20), comment='人数:如6-8人')
    difficulty = db.Column(db.String(10), comment='难度:简单/中等/困难')
    duration = db.Column(db.Integer, comment='时长(分钟)')
    price = db.Column(db.Float, default=0.0, comment='单价')

    # 关联
    sessions = db.relationship('Session', backref='script', lazy='dynamic')
    inventories = db.relationship('Inventory', backref='script', lazy='dynamic')

    def __repr__(self):
        return f'<Script {self.title}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        Returns:
            dict: 剧本信息字典
        """
        return {
            'id': self.id,
            'title': self.title,
            'script_type': self.script_type,
            'player_count': self.player_count,
            'difficulty': self.difficulty,
            'duration': self.duration,
            'price': self.price,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
