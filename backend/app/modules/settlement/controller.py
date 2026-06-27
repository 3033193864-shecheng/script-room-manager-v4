"""
Settlement（结算）模块

提供结算的控制层封装。
"""

from flask import request
from app.modules.settlement.service import SettlementService


class SettlementController:
    """结算控制器"""

    @staticmethod
    def get_all():
        """获取所有结算"""
        return SettlementService.get_all_settlements()

    @staticmethod
    def get_one(settlement_id):
        """获取单个结算"""
        return SettlementService.get_settlement_by_id(settlement_id)

    @staticmethod
    def get_by_session(session_id):
        """获取场次结算"""
        return SettlementService.get_settlement_by_session(session_id)

    @staticmethod
    def create(session_id):
        """创建结算"""
        return SettlementService.create_settlement(
            session_id=session_id,
            total_amount=request.form.get('total_amount', type=float, default=0),
            discount=request.form.get('discount', type=float, default=0),
            pay_method=request.form.get('pay_method', '现金'),
            note=request.form.get('note', '').strip() or None,
            member_id=request.form.get('member_id', type=int) or None
        )

    @staticmethod
    def delete(settlement_id):
        """删除结算"""
        SettlementService.delete_settlement(settlement_id)
