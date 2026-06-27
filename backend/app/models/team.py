"""拼车队伍模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Team(BaseMixin, db.Model):
    """拼车队伍"""
    __tablename__ = 'team'

    session_id = db.Column(db.Integer, db.ForeignKey('session.id'), comment='场次ID')
    leader_name = db.Column(db.String(50), comment='队长姓名')
    target_num = db.Column(db.Integer, comment='目标人数')
    current_num = db.Column(db.Integer, default=0, comment='当前人数')
    status = db.Column(db.String(20), default='招募中', comment='状态:招募中/已满员/已结束')

    # 关联
    session = db.relationship('Session', backref='teams', foreign_keys=[session_id])
    bookings = db.relationship('Booking', backref='team', lazy='dynamic')

    def __repr__(self):
        return f'<Team {self.id} {self.leader_name}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        外键字段返回关联对象的名称
        
        Returns:
            dict: 队伍信息字典
        """
        script_title = None
        if self.session and self.session.script:
            script_title = self.session.script.title
        
        return {
            'id': self.id,
            'session_id': self.session_id,
            'script_title': script_title,  # 返回剧本名称
            'leader_name': self.leader_name,
            'target_num': self.target_num,
            'current_num': self.current_num,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
