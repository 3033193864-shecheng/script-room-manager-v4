"""
Session（场次）模块

提供游戏场次的数据访问层封装。
"""

from app.models import Session, Booking
from app.extensions import db
from datetime import datetime


class SessionRepository:
    """场次数据访问层"""

    @staticmethod
    def list_all():
        """获取所有场次"""
        return Session.query.order_by(Session.created_at.desc()).all()

    @staticmethod
    def get_by_id(session_id):
        """根据ID获取场次"""
        return Session.query.get(session_id)

    @staticmethod
    def get_by_status(status):
        """根据状态获取场次"""
        return Session.query.filter_by(status=status).order_by(Session.start_time.desc()).all()

    @staticmethod
    def get_by_script(script_id):
        """根据剧本获取场次"""
        return Session.query.filter_by(script_id=script_id).order_by(Session.start_time.desc()).all()

    @staticmethod
    def get_upcoming():
        """获取待开场场次"""
        return Session.query.filter_by(status='待开场').order_by(Session.start_time.asc()).all()

    @staticmethod
    def create(script_id, room_id, host_id, start_time=None, status='待开场'):
        """创建场次"""
        session = Session(
            script_id=script_id,
            room_id=room_id,
            host_id=host_id,
            start_time=start_time,
            status=status
        )
        db.session.add(session)
        db.session.commit()
        return session

    @staticmethod
    def update(session_id, **kwargs):
        """更新场次"""
        session = Session.query.get(session_id)
        if not session:
            return None
        for key, value in kwargs.items():
            if hasattr(session, key):
                setattr(session, key, value)
        db.session.commit()
        return session

    @staticmethod
    def start_session(session_id):
        """开场（开始游戏）"""
        session = Session.query.get(session_id)
        if not session:
            return None
        
        session.status = '进行中'
        session.start_time = datetime.now()
        
        # 统计到场人数
        arrived = Booking.query.filter_by(session_id=session_id, status='已到场').all()
        session.player_count = sum(b.player_num for b in arrived)
        
        db.session.commit()
        return session

    @staticmethod
    def end_session(session_id):
        """结束场次"""
        session = Session.query.get(session_id)
        if not session:
            return None
        
        session.status = '已结束'
        session.end_time = datetime.now()
        db.session.commit()
        return session

    @staticmethod
    def delete(session_id):
        """删除场次"""
        session = Session.query.get(session_id)
        if not session:
            return False
        db.session.delete(session)
        db.session.commit()
        return True
