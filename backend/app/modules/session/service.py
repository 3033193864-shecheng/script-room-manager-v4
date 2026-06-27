"""
Session（场次）模块

提供游戏场次的业务逻辑层封装。
"""

from app.modules.session.repository import SessionRepository
from app.modules.booking.repository import BookingRepository
from app.common.exceptions import NotFoundError, ValidationError


class SessionService:
    """场次服务层"""

    @staticmethod
    def get_all_sessions():
        """获取所有场次"""
        sessions = SessionRepository.list_all()
        return [s.to_dict() for s in sessions]

    @staticmethod
    def get_session_by_id(session_id):
        """获取单个场次"""
        session = SessionRepository.get_by_id(session_id)
        if not session:
            raise NotFoundError('场次不存在')
        return session.to_dict()

    @staticmethod
    def get_upcoming_sessions():
        """获取待开场场次"""
        sessions = SessionRepository.get_upcoming()
        return [s.to_dict() for s in sessions]

    @staticmethod
    def create_session(script_id, room_id, host_id, start_time=None):
        """创建场次"""
        if not script_id:
            raise ValidationError('剧本ID不能为空')
        if not room_id:
            raise ValidationError('房间ID不能为空')
        if not host_id:
            raise ValidationError('主持人ID不能为空')
        
        session = SessionRepository.create(
            script_id=script_id,
            room_id=room_id,
            host_id=host_id,
            start_time=start_time
        )
        return session.to_dict()

    @staticmethod
    def update_session(session_id, **kwargs):
        """更新场次"""
        session = SessionRepository.update(session_id, **kwargs)
        if not session:
            raise NotFoundError('场次不存在')
        return session.to_dict()

    @staticmethod
    def start_session(session_id):
        """开场"""
        session = SessionRepository.start_session(session_id)
        if not session:
            raise NotFoundError('场次不存在')
        return session.to_dict()

    @staticmethod
    def end_session(session_id):
        """结束场次"""
        session = SessionRepository.end_session(session_id)
        if not session:
            raise NotFoundError('场次不存在')
        return session.to_dict()

    @staticmethod
    def get_session_bookings(session_id):
        """获取场次预约列表"""
        return BookingRepository.get_by_session(session_id)

    @staticmethod
    def delete_session(session_id):
        """删除场次"""
        success = SessionRepository.delete(session_id)
        if not success:
            raise NotFoundError('场次不存在')
