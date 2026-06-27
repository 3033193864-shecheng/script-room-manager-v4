"""
Statistics（统计）模块

提供统计的控制层封装。
"""

from flask import request
from app.modules.statistics.service import StatisticsService
from app.modules.statistics.repository import StatisticsRepository
from app.common.utils import str_to_date


class StatisticsController:
    """统计控制器"""

    @staticmethod
    def get_overview():
        """获取统计概览"""
        return StatisticsService.get_overview()

    @staticmethod
    def get_daily_stats():
        """获取每日统计"""
        days = request.args.get('days', type=int, default=7)
        return StatisticsService.get_daily_stats(days)

    @staticmethod
    def get_pay_method_stats():
        """获取支付方式统计"""
        return StatisticsService.get_pay_method_stats()

    @staticmethod
    def get_all():
        """获取所有统计记录"""
        return StatisticsService.get_all_records()

    @staticmethod
    def get_by_date():
        """获取指定日期统计"""
        date_str = request.args.get('date', '')
        if date_str:
            stat_date = str_to_date(date_str)
            return StatisticsService.get_record_by_date(stat_date)
        return None
