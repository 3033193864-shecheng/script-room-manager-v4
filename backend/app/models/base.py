"""
模型基类

所有模型继承 BaseMixin，自动获得 id、创建时间、更新时间字段。
"""

from datetime import datetime
from app.extensions import db


class BaseMixin:
    """公共字段混入类"""

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def save(self):
        """保存当前对象到数据库"""
        db.session.add(self)
        db.session.commit()

    def delete(self):
        """从数据库删除当前对象"""
        db.session.delete(self)
        db.session.commit()
