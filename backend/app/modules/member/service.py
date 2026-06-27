"""
Member（会员）模块

提供会员的业务逻辑层封装。
"""

from app.modules.member.repository import MemberRepository
from app.common.exceptions import NotFoundError, ValidationError


class MemberService:
    """会员服务层"""

    @staticmethod
    def get_all_members():
        """获取所有会员"""
        members = MemberRepository.list_all()
        return [m.to_dict() for m in members]

    @staticmethod
    def get_member_by_id(member_id):
        """获取单个会员"""
        member = MemberRepository.get_by_id(member_id)
        if not member:
            raise NotFoundError('会员不存在')
        return member.to_dict()

    @staticmethod
    def get_member_by_phone(phone):
        """根据手机号获取会员"""
        member = MemberRepository.get_by_phone(phone)
        if not member:
            raise NotFoundError('会员不存在')
        return member.to_dict()

    @staticmethod
    def create_member(name, phone, level='普通会员', gender=None):
        """创建会员"""
        if not name or not name.strip():
            raise ValidationError('姓名不能为空')
        if not phone or not phone.strip():
            raise ValidationError('手机号不能为空')
        
        # 检查手机号是否已存在
        existing = MemberRepository.get_by_phone(phone.strip())
        if existing:
            raise ValidationError('手机号已被使用')
        
        member = MemberRepository.create(
            name=name.strip(),
            phone=phone.strip(),
            level=level,
            gender=gender
        )
        return member.to_dict()

    @staticmethod
    def update_member(member_id, **kwargs):
        """更新会员信息"""
        member = MemberRepository.update(member_id, **kwargs)
        if not member:
            raise NotFoundError('会员不存在')
        return member.to_dict()

    @staticmethod
    def delete_member(member_id):
        """删除会员"""
        success = MemberRepository.delete(member_id)
        if not success:
            raise NotFoundError('会员不存在')

    @staticmethod
    def recharge(member_id, amount):
        """会员充值"""
        if amount <= 0:
            raise ValidationError('充值金额必须大于0')
        
        member = MemberRepository.recharge(member_id, amount)
        if not member:
            raise NotFoundError('会员不存在')
        return {
            'member': member.to_dict(),
            'recharged_amount': amount,
            'points_earned': int(amount)
        }

    @staticmethod
    def adjust_points(member_id, change_amount, reason='手动调整'):
        """调整积分"""
        member = MemberRepository.adjust_points(member_id, change_amount, reason)
        if not member:
            raise NotFoundError('会员不存在')
        return member.to_dict()

    @staticmethod
    def get_points_history(member_id):
        """获取积分流水"""
        points = MemberRepository.get_points_history(member_id)
        return [p.to_dict() for p in points]
