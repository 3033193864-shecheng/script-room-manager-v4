"""
Settlement（结算）模块

提供离场结算的数据访问层封装。
"""

from app.models import Settlement, Member, Point
from app.extensions import db
from app.common.utils import calc_points


class SettlementRepository:
    """结算数据访问层"""

    @staticmethod
    def list_all():
        """获取所有结算"""
        return Settlement.query.order_by(Settlement.created_at.desc()).all()

    @staticmethod
    def get_by_id(settlement_id):
        """根据ID获取结算"""
        return Settlement.query.get(settlement_id)

    @staticmethod
    def get_by_session(session_id):
        """根据场次获取结算"""
        return Settlement.query.filter_by(session_id=session_id).first()

    @staticmethod
    def get_by_date_range(start_date, end_date):
        """按日期范围获取结算"""
        return Settlement.query.filter(
            Settlement.created_at >= start_date,
            Settlement.created_at <= end_date
        ).order_by(Settlement.created_at.desc()).all()

    @staticmethod
    def create(session_id, total_amount, discount=0, pay_method='现金', points_earned=0, note=None, member_id=None):
        """创建结算"""
        actual_amount = total_amount - discount
        
        settlement = Settlement(
            session_id=session_id,
            total_amount=total_amount,
            discount=discount,
            actual_amount=actual_amount,
            pay_method=pay_method,
            points_earned=points_earned,
            note=note
        )
        db.session.add(settlement)
        
        # 如果是会员，累加积分并扣减余额
        if member_id:
            member = Member.query.get(member_id)
            if member:
                member.total_points += points_earned
                if pay_method == '会员余额':
                    member.balance -= actual_amount
                point_log = Point(
                    member_id=member_id,
                    change_amount=points_earned,
                    reason='消费获得',
                    balance_after=member.total_points
                )
                db.session.add(point_log)
        
        db.session.commit()
        return settlement

    @staticmethod
    def delete(settlement_id):
        """删除结算"""
        settlement = Settlement.query.get(settlement_id)
        if not settlement:
            return False
        db.session.delete(settlement)
        db.session.commit()
        return True
