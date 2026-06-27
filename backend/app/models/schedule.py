"""排班模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Schedule(BaseMixin, db.Model):
    """DM排班"""
    __tablename__ = 'schedule'

    host_id = db.Column(db.Integer, db.ForeignKey('host.id'), comment='DM ID')
    room_id = db.Column(db.Integer, db.ForeignKey('room.id'), comment='房间ID')
    work_date = db.Column(db.Date, comment='排班日期')
    shift = db.Column(db.String(20), comment='班次:早班/午班/晚班')
    status = db.Column(db.String(20), default='已排班', comment='状态:已排班/已签到/已完成')

    def __repr__(self):
        return f'<Schedule host={self.host_id} {self.work_date} {self.shift}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        外键字段返回关联对象的名称
        
        Returns:
            dict: 排班信息字典
        """
        host_name = None
        room_name = None
        
        if self.host:
            host_name = self.host.name
        if self.room:
            room_name = self.room.name
        
        return {
            'id': self.id,
            'host_id': self.host_id,
            'host_name': host_name,  # 返回DM名称
            'room_id': self.room_id,
            'room_name': room_name,  # 返回房间名称
            'work_date': self.work_date.strftime('%Y-%m-%d') if self.work_date else None,
            'shift': self.shift,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
