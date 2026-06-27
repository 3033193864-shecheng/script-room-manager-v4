"""评价模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Review(BaseMixin, db.Model):
    """顾客评价"""
    __tablename__ = 'review'

    session_id = db.Column(db.Integer, db.ForeignKey('session.id'), comment='场次ID')
    reviewer_name = db.Column(db.String(50), comment='评价人')
    rating = db.Column(db.Integer, comment='评分1-5')
    content = db.Column(db.Text, comment='评价内容')

    def __repr__(self):
        return f'<Review {self.id} rating={self.rating}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        外键字段返回关联对象的名称
        
        Returns:
            dict: 评价信息字典
        """
        script_title = None
        if self.session and self.session.script:
            script_title = self.session.script.title
        
        return {
            'id': self.id,
            'session_id': self.session_id,
            'script_title': script_title,  # 返回剧本名称
            'reviewer_name': self.reviewer_name,
            'rating': self.rating,
            'content': self.content,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
