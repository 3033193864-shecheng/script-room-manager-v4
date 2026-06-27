"""
Member（会员）模块

提供会员的控制层封装。
"""

from flask import request
from app.modules.member.service import MemberService


class MemberController:
    """会员控制器"""

    @staticmethod
    def get_all():
        """获取所有会员"""
        return MemberService.get_all_members()

    @staticmethod
    def get_one(member_id):
        """获取单个会员"""
        return MemberService.get_member_by_id(member_id)

    @staticmethod
    def get_by_phone():
        """根据手机号获取会员"""
        phone = request.args.get('phone', '')
        return MemberService.get_member_by_phone(phone)

    @staticmethod
    def create():
        """创建会员"""
        return MemberService.create_member(
            name=request.form.get('name', '').strip(),
            phone=request.form.get('phone', '').strip(),
            level=request.form.get('level', '普通会员').strip(),
            gender=request.form.get('gender', '').strip() or None
        )

    @staticmethod
    def update(member_id):
        """更新会员"""
        kwargs = {}
        for field in ['name', 'phone', 'level', 'gender']:
            val = request.form.get(field)
            if val:
                kwargs[field] = val.strip()
        
        balance = request.form.get('balance', type=float)
        if balance is not None:
            kwargs['balance'] = balance
        
        return MemberService.update_member(member_id, **kwargs)

    @staticmethod
    def delete(member_id):
        """删除会员"""
        MemberService.delete_member(member_id)

    @staticmethod
    def recharge(member_id):
        """会员充值"""
        amount = request.form.get('amount', type=float, default=0)
        return MemberService.recharge(member_id, amount)

    @staticmethod
    def adjust_points(member_id):
        """调整积分"""
        change_amount = request.form.get('change_amount', type=int, default=0)
        reason = request.form.get('reason', '手动调整').strip()
        return MemberService.adjust_points(member_id, change_amount, reason)

    @staticmethod
    def get_points_history(member_id):
        """获取积分流水"""
        return MemberService.get_points_history(member_id)
