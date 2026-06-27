"""DM/主持人模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Host(BaseMixin, db.Model):
    """DM（剧本杀主持人）/ 密室主持人"""
    __tablename__ = 'host'

    name = db.Column(db.String(50), nullable=False, comment='姓名')
    phone = db.Column(db.String(20), comment='手机号')
    skill_tags = db.Column(db.String(200), comment='擅长标签,逗号分隔')
    status = db.Column(db.String(10), default='在岗', comment='状态:在岗/休息/离职')

    # 关联
    schedules = db.relationship('Schedule', backref='host', lazy='dynamic')
    sessions = db.relationship('Session', backref='host', lazy='dynamic')

    def __repr__(self):
        return f'<Host {self.name}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        Returns:
            dict: 主持人信息字典
        """
        return {
            'id': self.id,
            'name': self.name,
            'phone': self.phone,
            'skill_tags': self.skill_tags,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
