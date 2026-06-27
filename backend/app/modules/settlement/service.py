"""
Settlement（结算）模块

提供离场结算的业务逻辑层封装。
"""

from app.modules.settlement.repository import SettlementRepository
from app.common.exceptions import NotFoundError, ValidationError
from app.common.utils import calc_points


class SettlementService:
    """结算服务层"""

    @staticmethod
    def get_all_settlements():
        """获取所有结算"""
        settlements = SettlementRepository.list_all()
        return [s.to_dict() for s in settlements]

    @staticmethod
    def get_settlement_by_id(settlement_id):
        """获取单个结算"""
        settlement = SettlementRepository.get_by_id(settlement_id)
        if not settlement:
            raise NotFoundError('结算记录不存在')
        return settlement.to_dict()

    @staticmethod
    def get_settlement_by_session(session_id):
        """获取场次的结算"""
        settlement = SettlementRepository.get_by_session(session_id)
        if settlement:
            return settlement.to_dict()
        return None

    @staticmethod
    def create_settlement(session_id, total_amount, discount=0, pay_method='现金', note=None, member_id=None):
        """创建结算"""
        if not session_id:
            raise ValidationError('场次ID不能为空')
        if total_amount < 0:
            raise ValidationError('总金额不能为负')
        if discount < 0:
            raise ValidationError('折扣不能为负')
        
        actual_amount = total_amount - discount
        points_earned = calc_points(actual_amount)
        
        settlement = SettlementRepository.create(
            session_id=session_id,
            total_amount=total_amount,
            discount=discount,
            pay_method=pay_method,
            points_earned=points_earned,
            note=note,
            member_id=member_id
        )
        return settlement.to_dict()

    @staticmethod
    def delete_settlement(settlement_id):
        """删除结算"""
        success = SettlementRepository.delete(settlement_id)
        if not success:
            raise NotFoundError('结算记录不存在')
