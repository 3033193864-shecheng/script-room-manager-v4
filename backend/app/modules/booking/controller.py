"""
Booking（预约）模块

提供预约的控制层封装。
"""

from flask import request
from app.modules.booking.service import BookingService


class BookingController:
    """预约控制器"""

    @staticmethod
    def get_all():
        """获取所有预约"""
        return BookingService.get_all_bookings()

    @staticmethod
    def get_one(booking_id):
        """获取单个预约"""
        return BookingService.get_booking_by_id(booking_id)

    @staticmethod
    def get_by_session(session_id):
        """获取场次预约"""
        return BookingService.get_bookings_by_session(session_id)

    @staticmethod
    def create():
        """创建预约"""
        return BookingService.create_booking(
            session_id=request.form.get('session_id', type=int),
            player_name=request.form.get('player_name', '').strip(),
            phone=request.form.get('phone', '').strip(),
            player_num=request.form.get('player_num', type=int, default=1),
            member_id=request.form.get('member_id', type=int) or None
        )

    @staticmethod
    def cancel(booking_id):
        """取消预约"""
        return BookingService.cancel_booking(booking_id)

    @staticmethod
    def arrive(booking_id):
        """预约到场"""
        return BookingService.arrive_booking(booking_id)

    @staticmethod
    def delete(booking_id):
        """删除预约"""
        BookingService.delete_booking(booking_id)
