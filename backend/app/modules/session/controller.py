"""
Session（场次）模块

提供场次的控制层封装。
"""

from flask import request
from app.modules.session.service import SessionService
from app.common.utils import str_to_datetime


class SessionController:
    """场次控制器"""

    @staticmethod
    def get_all():
        """获取所有场次"""
        return SessionService.get_all_sessions()

    @staticmethod
    def get_one(session_id):
        """获取单个场次"""
        return SessionService.get_session_by_id(session_id)

    @staticmethod
    def get_upcoming():
        """获取待开场场次"""
        return SessionService.get_upcoming_sessions()

    @staticmethod
    def create():
        """创建场次"""
        start_time_str = request.form.get('start_time', '')
        start_time = str_to_datetime(start_time_str) if start_time_str else None
        
        return SessionService.create_session(
            script_id=request.form.get('script_id', type=int),
            room_id=request.form.get('room_id', type=int),
            host_id=request.form.get('host_id', type=int),
            start_time=start_time
        )

    @staticmethod
    def update(session_id):
        """更新场次"""
        kwargs = {}
        
        start_time_str = request.form.get('start_time', '')
        if start_time_str:
            kwargs['start_time'] = str_to_datetime(start_time_str)
        
        status = request.form.get('status')
        if status:
            kwargs['status'] = status
        
        player_count = request.form.get('player_count', type=int)
        if player_count is not None:
            kwargs['player_count'] = player_count
        
        return SessionService.update_session(session_id, **kwargs)

    @staticmethod
    def start(session_id):
        """开场"""
        return SessionService.start_session(session_id)

    @staticmethod
    def end(session_id):
        """结束场次"""
        return SessionService.end_session(session_id)

    @staticmethod
    def get_bookings(session_id):
        """获取场次预约"""
        bookings = SessionService.get_session_bookings(session_id)
        return [b.to_dict() for b in bookings]

    @staticmethod
    def delete(session_id):
        """删除场次"""
        SessionService.delete_session(session_id)
