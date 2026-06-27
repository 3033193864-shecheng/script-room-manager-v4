"""
Statistics（统计）模块

提供营收统计的数据访问层封装。
"""

from app.models import Statistics, Settlement, Session
from app.extensions import db
from sqlalchemy import func
from datetime import datetime, timedelta


class StatisticsRepository:
    """统计数据访问层"""

    @staticmethod
    def list_all():
        """获取所有统计记录"""
        return Statistics.query.order_by(Statistics.stat_date.desc()).all()

    @staticmethod
    def get_by_id(stat_id):
        """根据ID获取统计"""
        return Statistics.query.get(stat_id)

    @staticmethod
    def get_by_date(stat_date):
        """根据日期获取统计"""
        return Statistics.query.filter_by(stat_date=stat_date).first()

    @staticmethod
    def get_total_revenue():
        """获取总营收"""
        result = db.session.query(func.sum(Settlement.actual_amount)).scalar()
        return result or 0

    @staticmethod
    def get_total_sessions():
        """获取总场次（已结束）"""
        return Session.query.filter_by(status='已结束').count()

    @staticmethod
    def get_total_players():
        """获取总人次"""
        result = db.session.query(func.sum(Session.player_count)).scalar()
        return result or 0

    @staticmethod
    def get_daily_stats(days=7):
        """获取近N天每日统计"""
        today = datetime.now().date()
        stats = []
        for i in range(days - 1, -1, -1):
            d = today - timedelta(days=i)
            rev = db.session.query(func.sum(Settlement.actual_amount)).filter(
                func.date(Settlement.created_at) == d
            ).scalar() or 0
            cnt = Session.query.filter(
                func.date(Session.end_time) == d,
                Session.status == '已结束'
            ).count()
            stats.append({
                'date': d.strftime('%Y-%m-%d'),
                'revenue': float(rev),
                'sessions': cnt
            })
        return stats

    @staticmethod
    def get_pay_method_stats():
        """获取支付方式统计"""
        results = db.session.query(
            Settlement.pay_method, func.sum(Settlement.actual_amount)
        ).group_by(Settlement.pay_method).all()
        return [{'method': m, 'amount': float(a)} for m, a in results]

    @staticmethod
    def create_or_update(stat_date, session_count=0, player_count=0, total_revenue=0):
        """创建或更新统计"""
        stat = Statistics.query.filter_by(stat_date=stat_date).first()
        if stat:
            stat.session_count = session_count
            stat.player_count = player_count
            stat.total_revenue = total_revenue
            if player_count > 0:
                stat.avg_per_player = total_revenue / player_count
        else:
            stat = Statistics(
                stat_date=stat_date,
                session_count=session_count,
                player_count=player_count,
                total_revenue=total_revenue,
                avg_per_player=total_revenue / player_count if player_count > 0 else 0
            )
            db.session.add(stat)
        db.session.commit()
        return stat
