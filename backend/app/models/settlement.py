"""结算模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Settlement(BaseMixin, db.Model):
    """离场结算"""
    __tablename__ = 'settlement'

    session_id = db.Column(db.Integer, db.ForeignKey('session.id'), comment='场次ID')
    total_amount = db.Column(db.Float, default=0.0, comment='总金额')
    discount = db.Column(db.Float, default=0.0, comment='折扣金额')
    actual_amount = db.Column(db.Float, default=0.0, comment='实付金额')
    pay_method = db.Column(db.String(20), comment='支付方式:现金/微信/支付宝/会员余额')
    points_earned = db.Column(db.Integer, default=0, comment='获得积分')
    note = db.Column(db.String(200), comment='备注')

    def __repr__(self):
        return f'<Settlement {self.id} ¥{self.actual_amount}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        外键字段返回关联对象的名称
        
        Returns:
            dict: 结算信息字典
        """
        script_title = None
        host_name = None
        if self.session:
            script_title = self.session.script.title if self.session.script else None
            host_name = self.session.host.name if self.session.host else None
        
        return {
            'id': self.id,
            'session_id': self.session_id,
            'script_title': script_title,  # 返回剧本名称
            'host_name': host_name,  # 返回DM名称
            'total_amount': self.total_amount,
            'discount': self.discount,
            'actual_amount': self.actual_amount,
            'pay_method': self.pay_method,
            'points_earned': self.points_earned,
            'note': self.note,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
