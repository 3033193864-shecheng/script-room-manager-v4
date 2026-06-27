"""玩家模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Player(BaseMixin, db.Model):
    """玩家（非会员顾客）"""
    __tablename__ = 'player'

    nickname = db.Column(db.String(50), nullable=False, comment='昵称')
    phone = db.Column(db.String(20), unique=True, nullable=False, comment='手机号')
    gender = db.Column(db.String(4), comment='性别')
    note = db.Column(db.String(200), comment='备注')

    # 关联
    bookings = db.relationship('Booking', backref='player', lazy='dynamic')

    def __repr__(self):
        return f'<Player {self.nickname}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        Returns:
            dict: 玩家信息字典
        """
        return {
            'id': self.id,
            'nickname': self.nickname,
            'phone': self.phone,
            'gender': self.gender,
            'note': self.note,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
