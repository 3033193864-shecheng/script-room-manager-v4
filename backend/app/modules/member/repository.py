"""
Member（会员）模块

提供会员的数据访问层封装。
"""

from app.models import Member, Point
from app.extensions import db


class MemberRepository:
    """会员数据访问层"""

    @staticmethod
    def list_all():
        """获取所有会员"""
        return Member.query.order_by(Member.created_at.desc()).all()

    @staticmethod
    def get_by_id(member_id):
        """根据ID获取会员"""
        return Member.query.get(member_id)

    @staticmethod
    def get_by_phone(phone):
        """根据手机号获取会员"""
        return Member.query.filter_by(phone=phone).first()

    @staticmethod
    def get_by_level(level):
        """根据等级获取会员"""
        return Member.query.filter_by(level=level).all()

    @staticmethod
    def create(name, phone, level='普通会员', gender=None, balance=0):
        """创建会员"""
        member = Member(
            name=name,
            phone=phone,
            level=level,
            gender=gender,
            balance=balance
        )
        db.session.add(member)
        db.session.commit()
        return member

    @staticmethod
    def update(member_id, **kwargs):
        """更新会员信息"""
        member = Member.query.get(member_id)
        if not member:
            return None
        for key, value in kwargs.items():
            if hasattr(member, key):
                setattr(member, key, value)
        db.session.commit()
        return member

    @staticmethod
    def delete(member_id):
        """删除会员"""
        member = Member.query.get(member_id)
        if not member:
            return False
        db.session.delete(member)
        db.session.commit()
        return True

    @staticmethod
    def recharge(member_id, amount):
        """会员充值"""
        member = Member.query.get(member_id)
        if not member:
            return None
        
        member.balance += amount
        point_change = int(amount)
        member.total_points += point_change
        
        # 记录积分流水
        point_log = Point(
            member_id=member_id,
            change_amount=point_change,
            reason='充值',
            balance_after=member.total_points
        )
        db.session.add(point_log)
        db.session.commit()
        return member

    @staticmethod
    def adjust_points(member_id, change_amount, reason='手动调整'):
        """调整积分"""
        member = Member.query.get(member_id)
        if not member:
            return None
        
        member.total_points += change_amount
        point_log = Point(
            member_id=member_id,
            change_amount=change_amount,
            reason=reason,
            balance_after=member.total_points
        )
        db.session.add(point_log)
        db.session.commit()
        return member

    @staticmethod
    def get_points_history(member_id):
        """获取会员积分流水"""
        return Point.query.filter_by(member_id=member_id).order_by(Point.created_at.desc()).all()
