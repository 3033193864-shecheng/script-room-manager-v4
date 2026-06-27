"""
Statistics（统计）模块

提供营收统计的业务逻辑层封装。
"""

from app.modules.statistics.repository import StatisticsRepository
from app.common.exceptions import NotFoundError


class StatisticsService:
    """统计服务层"""

    @staticmethod
    def get_overview():
        """获取统计概览"""
        total_revenue = StatisticsRepository.get_total_revenue()
        total_sessions = StatisticsRepository.get_total_sessions()
        total_players = StatisticsRepository.get_total_players()
        avg_per_player = total_revenue / total_players if total_players > 0 else 0

        return {
            'total_revenue': total_revenue,
            'total_sessions': total_sessions,
            'total_players': total_players,
            'avg_per_player': round(avg_per_player, 2)
        }

    @staticmethod
    def get_daily_stats(days=7):
        """获取近N天每日统计"""
        return StatisticsRepository.get_daily_stats(days)

    @staticmethod
    def get_pay_method_stats():
        """获取支付方式统计"""
        return StatisticsRepository.get_pay_method_stats()

    @staticmethod
    def get_all_records():
        """获取所有统计记录"""
        records = StatisticsRepository.list_all()
        return [r.to_dict() for r in records]

    @staticmethod
    def get_record_by_date(stat_date):
        """获取指定日期统计"""
        record = StatisticsRepository.get_by_date(stat_date)
        if record:
            return record.to_dict()
        return None
