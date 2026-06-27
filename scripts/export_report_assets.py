"""
导出报告素材（截图、数据等）

用法:
    # 从项目根目录运行
    python scripts/export_report_assets.py
    # 或从 backend 目录运行
    cd backend && python scripts/export_report_assets.py
"""

import sys
import os
import json
from datetime import datetime

# 兼容从根目录或 backend 目录运行
_backend_dir = os.path.join(os.path.dirname(__file__), '..', 'backend')
if os.path.isdir(_backend_dir):
    sys.path.insert(0, os.path.abspath(_backend_dir))
else:
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app import create_app
from app.extensions import db
from app.models import (Player, Member, Host, Room, Script, Session,
                        Booking, Team, Schedule, Review, Inventory,
                        Settlement, Point, Statistics)

flask_app = create_app()

# 输出目录：优先项目根目录下的 reports/
_script_dir = os.path.dirname(os.path.abspath(__file__))
_root_dir = os.path.dirname(_script_dir)
_backend_dir = os.path.join(_root_dir, 'backend')
if os.path.isdir(_backend_dir):
    OUTPUT_DIR = os.path.join(_root_dir, 'reports')
else:
    OUTPUT_DIR = os.path.join(_root_dir, '..', 'reports')
os.makedirs(OUTPUT_DIR, exist_ok=True)


def export_summary():
    """导出系统概览数据"""
    with flask_app.app_context():
        data = {
            'export_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'statistics': {
                'players': Player.query.count(),
                'members': Member.query.count(),
                'hosts': Host.query.filter_by(status='在岗').count(),
                'rooms': Room.query.filter_by(status='可用').count(),
                'scripts': Script.query.count(),
                'sessions_total': Session.query.count(),
                'sessions_pending': Session.query.filter_by(status='待开场').count(),
                'sessions_playing': Session.query.filter_by(status='进行中').count(),
                'sessions_finished': Session.query.filter_by(status='已结束').count(),
                'bookings_total': Booking.query.count(),
                'settlements_total': Settlement.query.count(),
            }
        }

        filepath = os.path.join(OUTPUT_DIR, 'system_summary.json')
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f'✅ 系统概览已导出到 {filepath}')


def export_business_data():
    """导出业务数据"""
    with flask_app.app_context():
        # 营收汇总
        from sqlalchemy import func
        total_revenue = db.session.query(func.sum(Settlement.actual_amount)).scalar() or 0
        total_discount = db.session.query(func.sum(Settlement.discount)).scalar() or 0

        # 各剧本场次统计
        script_stats = []
        for s in Script.query.all():
            session_count = Session.query.filter_by(script_id=s.id).count()
            script_stats.append({
                'title': s.title,
                'type': s.script_type,
                'sessions': session_count,
            })

        # DM工作统计
        host_stats = []
        for h in Host.query.filter_by(status='在岗').all():
            schedule_count = Schedule.query.filter_by(host_id=h.id).count()
            session_count = Session.query.filter_by(host_id=h.id).count()
            host_stats.append({
                'name': h.name,
                'schedules': schedule_count,
                'sessions': session_count,
            })

        data = {
            'total_revenue': float(total_revenue),
            'total_discount': float(total_discount),
            'script_stats': script_stats,
            'host_stats': host_stats,
        }

        filepath = os.path.join(OUTPUT_DIR, 'business_data.json')
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f'✅ 业务数据已导出到 {filepath}')


if __name__ == '__main__':
    export_summary()
    export_business_data()
