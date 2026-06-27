"""
Script（剧本）模块

提供剧本/密室主题的数据访问层封装。
"""

from app.models import Script
from app.extensions import db


class ScriptRepository:
    """剧本数据访问层"""

    @staticmethod
    def list_all():
        """获取所有剧本"""
        return Script.query.order_by(Script.created_at.desc()).all()

    @staticmethod
    def get_by_id(script_id):
        """根据ID获取剧本"""
        return Script.query.get(script_id)

    @staticmethod
    def get_by_type(script_type):
        """根据类型获取剧本"""
        return Script.query.filter_by(script_type=script_type).all()

    @staticmethod
    def get_by_difficulty(difficulty):
        """根据难度获取剧本"""
        return Script.query.filter_by(difficulty=difficulty).all()

    @staticmethod
    def search(keyword):
        """搜索剧本（按标题）"""
        return Script.query.filter(Script.title.like(f'%{keyword}%')).all()

    @staticmethod
    def create(title, script_type=None, player_count=None, difficulty=None, duration=None, price=0):
        """创建剧本"""
        script = Script(
            title=title,
            script_type=script_type,
            player_count=player_count,
            difficulty=difficulty,
            duration=duration,
            price=price
        )
        db.session.add(script)
        db.session.commit()
        return script

    @staticmethod
    def update(script_id, **kwargs):
        """更新剧本"""
        script = Script.query.get(script_id)
        if not script:
            return None
        for key, value in kwargs.items():
            if hasattr(script, key):
                setattr(script, key, value)
        db.session.commit()
        return script

    @staticmethod
    def delete(script_id):
        """删除剧本"""
        script = Script.query.get(script_id)
        if not script:
            return False
        db.session.delete(script)
        db.session.commit()
        return True
