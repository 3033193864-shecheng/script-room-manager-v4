"""
Booking（预约）模块

提供预约记录的数据访问层封装。
"""

from app.models import Booking, Player
from app.extensions import db


class BookingRepository:
    """预约数据访问层"""

    @staticmethod
    def list_all():
        """获取所有预约"""
        return Booking.query.order_by(Booking.created_at.desc()).all()

    @staticmethod
    def get_by_id(booking_id):
        """根据ID获取预约"""
        return Booking.query.get(booking_id)

    @staticmethod
    def get_by_session(session_id):
        """根据场次获取预约列表"""
        return Booking.query.filter_by(session_id=session_id).order_by(Booking.created_at.desc()).all()

    @staticmethod
    def get_by_player(player_id):
        """根据玩家获取预约列表"""
        return Booking.query.filter_by(player_id=player_id).order_by(Booking.created_at.desc()).all()

    @staticmethod
    def get_by_status(status):
        """根据状态获取预约"""
        return Booking.query.filter_by(status=status).order_by(Booking.created_at.desc()).all()

    @staticmethod
    def get_arrived_by_session(session_id):
        """获取场次已到场预约"""
        return Booking.query.filter_by(session_id=session_id, status='已到场').all()

    @staticmethod
    def create(session_id, player_id, player_name, phone, player_num=1, member_id=None, team_id=None, status='已预约'):
        """创建预约"""
        booking = Booking(
            session_id=session_id,
            player_id=player_id,
            member_id=member_id,
            team_id=team_id,
            player_name=player_name,
            phone=phone,
            player_num=player_num,
            status=status
        )
        db.session.add(booking)
        db.session.commit()
        return booking

    @staticmethod
    def update_status(booking_id, status):
        """更新预约状态"""
        booking = Booking.query.get(booking_id)
        if not booking:
            return None
        booking.status = status
        db.session.commit()
        return booking

    @staticmethod
    def delete(booking_id):
        """删除预约"""
        booking = Booking.query.get(booking_id)
        if not booking:
            return False
        db.session.delete(booking)
        db.session.commit()
        return True

    @staticmethod
    def find_or_create_player(phone, nickname=None):
        """查找或创建玩家"""
        player = Player.query.filter_by(phone=phone).first()
        if not player:
            player = Player(
                nickname=nickname or phone,
                phone=phone
            )
            db.session.add(player)
            db.session.flush()
        return player
