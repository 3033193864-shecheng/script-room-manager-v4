"""场次模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Session(BaseMixin, db.Model):
    """游戏场次"""
    __tablename__ = 'session'

    script_id = db.Column(db.Integer, db.ForeignKey('script.id'), comment='剧本ID')
    room_id = db.Column(db.Integer, db.ForeignKey('room.id'), comment='房间ID')
    host_id = db.Column(db.Integer, db.ForeignKey('host.id'), comment='DM ID')
    start_time = db.Column(db.DateTime, comment='开场时间')
    end_time = db.Column(db.DateTime, comment='结束时间')
    status = db.Column(db.String(20), default='待开场', comment='状态:待开场/进行中/已结束')
    player_count = db.Column(db.Integer, default=0, comment='实际人数')

    # 关联
    bookings = db.relationship('Booking', backref='session', lazy='dynamic')
    settlements = db.relationship('Settlement', backref='session', lazy='dynamic')
    reviews = db.relationship('Review', backref='session', lazy='dynamic')

    def __repr__(self):
        return f'<Session {self.id} {self.status}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        外键字段返回关联对象的名称（script_id 返回 script_title 等）
        
        Returns:
            dict: 场次信息字典
        """
        # 获取关联对象的名称
        script_title = None
        room_name = None
        host_name = None
        
        if self.script:
            script_title = self.script.title
        if self.room:
            room_name = self.room.name
        if self.host:
            host_name = self.host.name
        
        return {
            'id': self.id,
            'script_id': self.script_id,
            'script_title': script_title,  # 返回剧本名称
            'room_id': self.room_id,
            'room_name': room_name,  # 返回房间名称
            'host_id': self.host_id,
            'host_name': host_name,  # 返回DM名称
            'start_time': self.start_time.strftime('%Y-%m-%d %H:%M:%S') if self.start_time else None,
            'end_time': self.end_time.strftime('%Y-%m-%d %H:%M:%S') if self.end_time else None,
            'status': self.status,
            'player_count': self.player_count,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
