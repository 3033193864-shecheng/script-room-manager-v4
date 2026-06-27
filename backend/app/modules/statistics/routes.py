"""营收统计 - 路由层"""

from flask import Blueprint, render_template, request
from app.extensions import db
from app.models import Settlement, Session, Statistics
from sqlalchemy import func
from datetime import datetime, timedelta

statistics_bp = Blueprint('statistics', __name__, template_folder='../../templates/statistics')


@statistics_bp.route('/')
def index():
    """统计概览"""
    # 总营收
    total_revenue = db.session.query(func.sum(Settlement.actual_amount)).scalar() or 0
    # 总场次
    total_sessions = Session.query.filter_by(status='已结束').count()
    # 总人次
    total_players = db.session.query(func.sum(Session.player_count)).scalar() or 0
    # 平均消费
    avg_per_player = total_revenue / total_players if total_players > 0 else 0

    # 近7天营收
    today = datetime.now().date()
    daily_stats = []
    for i in range(6, -1, -1):
        d = today - timedelta(days=i)
        rev = db.session.query(func.sum(Settlement.actual_amount)).filter(
            func.date(Settlement.created_at) == d
        ).scalar() or 0
        cnt = Session.query.filter(
            func.date(Session.end_time) == d,
            Session.status == '已结束'
        ).count()
        daily_stats.append({'date': d.strftime('%m-%d'), 'revenue': rev, 'sessions': cnt})

    # 各支付方式占比
    pay_stats = db.session.query(
        Settlement.pay_method, func.sum(Settlement.actual_amount)
    ).group_by(Settlement.pay_method).all()
    pay_data = [{'method': m, 'amount': a} for m, a in pay_stats]

    return render_template('statistics/index.html',
                           total_revenue=total_revenue,
                           total_sessions=total_sessions,
                           total_players=total_players,
                           avg_per_player=avg_per_player,
                           daily_stats=daily_stats,
                           pay_data=pay_data)


@statistics_bp.route('/settlements')
def settlement_list():
    """结算明细"""
    settlements = Settlement.query.order_by(Settlement.created_at.desc()).all()
    return render_template('statistics/settlements.html', settlements=settlements)
