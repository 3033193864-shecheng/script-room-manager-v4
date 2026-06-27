"""房间模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Room(BaseMixin, db.Model):
    """游戏房间"""
    __tablename__ = 'room'

    name = db.Column(db.String(50), nullable=False, comment='房间名')
    room_type = db.Column(db.String(20), comment='类型:剧本杀/密室')
    capacity = db.Column(db.Integer, nullable=False, comment='容纳人数')
    status = db.Column(db.String(10), default='可用', comment='状态:可用/维护中')

    # 关联
    sessions = db.relationship('Session', backref='room', lazy='dynamic')
    schedules = db.relationship('Schedule', backref='room', lazy='dynamic')

    def __repr__(self):
        return f'<Room {self.name}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        Returns:
            dict: 房间信息字典
        """
        return {
            'id': self.id,
            'name': self.name,
            'room_type': self.room_type,
            'capacity': self.capacity,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
