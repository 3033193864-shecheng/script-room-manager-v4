"""会员模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Member(BaseMixin, db.Model):
    """会员（充值消费的顾客）"""
    __tablename__ = 'member'

    name = db.Column(db.String(50), nullable=False, comment='姓名')
    phone = db.Column(db.String(20), unique=True, nullable=False, comment='手机号')
    level = db.Column(db.String(20), default='普通会员', comment='会员等级')
    balance = db.Column(db.Float, default=0.0, comment='账户余额')
    total_points = db.Column(db.Integer, default=0, comment='累计积分')
    gender = db.Column(db.String(4), comment='性别')

    # 关联
    points = db.relationship('Point', backref='member', lazy='dynamic')
    bookings = db.relationship('Booking', backref='member', lazy='dynamic')

    def __repr__(self):
        return f'<Member {self.name}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        Returns:
            dict: 会员信息字典
        """
        return {
            'id': self.id,
            'name': self.name,
            'phone': self.phone,
            'level': self.level,
            'balance': self.balance,
            'total_points': self.total_points,
            'gender': self.gender,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
