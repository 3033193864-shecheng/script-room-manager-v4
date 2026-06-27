"""积分流水模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Point(BaseMixin, db.Model):
    """积分流水"""
    __tablename__ = 'point'

    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), comment='会员ID')
    change_amount = db.Column(db.Integer, comment='积分变动(正=获得,负=消耗)')
    reason = db.Column(db.String(100), comment='原因:消费获得/签到/兑换/手动调整')
    balance_after = db.Column(db.Integer, comment='变动后余额')

    def __repr__(self):
        return f'<Point member={self.member_id} {self.change_amount}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        外键字段返回关联对象的名称
        
        Returns:
            dict: 积分流水信息字典
        """
        member_name = None
        if self.member:
            member_name = self.member.name
        
        return {
            'id': self.id,
            'member_id': self.member_id,
            'member_name': member_name,  # 返回会员名称
            'change_amount': self.change_amount,
            'reason': self.reason,
            'balance_after': self.balance_after,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
