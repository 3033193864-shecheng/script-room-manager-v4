"""营收统计模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Statistics(BaseMixin, db.Model):
    """日营收统计"""
    __tablename__ = 'statistics'

    stat_date = db.Column(db.Date, comment='统计日期')
    session_count = db.Column(db.Integer, default=0, comment='开场场次')
    player_count = db.Column(db.Integer, default=0, comment='接待人数')
    total_revenue = db.Column(db.Float, default=0.0, comment='总营收')
    avg_per_player = db.Column(db.Float, default=0.0, comment='人均消费')

    def __repr__(self):
        return f'<Statistics {self.stat_date} ¥{self.total_revenue}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        Returns:
            dict: 统计数据字典
        """
        return {
            'id': self.id,
            'stat_date': self.stat_date.strftime('%Y-%m-%d') if self.stat_date else None,
            'session_count': self.session_count,
            'player_count': self.player_count,
            'total_revenue': self.total_revenue,
            'avg_per_player': self.avg_per_player,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
