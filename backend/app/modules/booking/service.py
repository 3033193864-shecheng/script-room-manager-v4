"""
Booking（预约）模块

提供预约记录的业务逻辑层封装。
"""

from app.modules.booking.repository import BookingRepository
from app.common.exceptions import NotFoundError, ValidationError


class BookingService:
    """预约服务层"""

    @staticmethod
    def get_all_bookings():
        """获取所有预约"""
        bookings = BookingRepository.list_all()
        return [b.to_dict() for b in bookings]

    @staticmethod
    def get_booking_by_id(booking_id):
        """获取单个预约"""
        booking = BookingRepository.get_by_id(booking_id)
        if not booking:
            raise NotFoundError('预约不存在')
        return booking.to_dict()

    @staticmethod
    def get_bookings_by_session(session_id):
        """获取场次的预约列表"""
        bookings = BookingRepository.get_by_session(session_id)
        return [b.to_dict() for b in bookings]

    @staticmethod
    def create_booking(session_id, player_name, phone, player_num=1, member_id=None):
        """创建预约"""
        if not session_id:
            raise ValidationError('场次ID不能为空')
        if not phone or not phone.strip():
            raise ValidationError('手机号不能为空')
        if player_num < 1:
            raise ValidationError('预约人数必须大于0')
        
        # 查找或创建玩家
        player = BookingRepository.find_or_create_player(
            phone=phone.strip(),
            nickname=player_name.strip() if player_name else None
        )
        
        booking = BookingRepository.create(
            session_id=session_id,
            player_id=player.id,
            player_name=player_name.strip() if player_name else phone,
            phone=phone.strip(),
            player_num=player_num,
            member_id=member_id
        )
        return booking.to_dict()

    @staticmethod
    def cancel_booking(booking_id):
        """取消预约"""
        booking = BookingRepository.update_status(booking_id, '已取消')
        if not booking:
            raise NotFoundError('预约不存在')
        return booking.to_dict()

    @staticmethod
    def arrive_booking(booking_id):
        """预约到场签到"""
        booking = BookingRepository.update_status(booking_id, '已到场')
        if not booking:
            raise NotFoundError('预约不存在')
        return booking.to_dict()

    @staticmethod
    def delete_booking(booking_id):
        """删除预约"""
        success = BookingRepository.delete(booking_id)
        if not success:
            raise NotFoundError('预约不存在')

    @staticmethod
    def get_session_arrived_count(session_id):
        """获取场次已到场人数"""
        bookings = BookingRepository.get_arrived_by_session(session_id)
        return sum(b.player_num for b in bookings)
