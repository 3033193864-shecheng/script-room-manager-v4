"""
初始化数据库 + 种子数据

用法:
    # 从项目根目录运行
    python scripts/init_db.py
    # 或从 backend 目录运行
    cd backend && python scripts/init_db.py
"""

import sys
import os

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


def seed():
    with flask_app.app_context():
        # 先清空再建表
        db.drop_all()
        db.create_all()
        print('✅ 数据库表已创建')

        # === DM/主持人 ===
        hosts = [
            Host(name='张明', phone='13800001001', skill_tags='推理,恐怖', status='在岗'),
            Host(name='李雪', phone='13800001002', skill_tags='情感,阵营', status='在岗'),
            Host(name='王浩', phone='13800001003', skill_tags='密室,推理', status='休息'),
        ]
        db.session.add_all(hosts)
        db.session.flush()

        # === 房间 ===
        rooms = [
            Room(name='密室A-生化危机', room_type='密室', capacity=8, status='可用'),
            Room(name='密室B-古墓探秘', room_type='密室', capacity=6, status='可用'),
            Room(name='剧本1号房', room_type='剧本杀', capacity=8, status='可用'),
            Room(name='剧本2号房', room_type='剧本杀', capacity=6, status='维护中'),
        ]
        db.session.add_all(rooms)
        db.session.flush()

        # === 剧本 ===
        scripts = [
            Script(title='年轮', script_type='推理', player_count='5-7人', difficulty='中等', duration=240, price=128),
            Script(title='你好', script_type='情感', player_count='6-8人', difficulty='简单', duration=300, price=148),
            Script(title='病娇男孩的精分日记', script_type='恐怖', player_count='6人', difficulty='困难', duration=240, price=138),
            Script(title='孤城', script_type='阵营', player_count='7-9人', difficulty='中等', duration=300, price=158),
            Script(title='来电', script_type='推理', player_count='6人', difficulty='简单', duration=180, price=108),
        ]
        db.session.add_all(scripts)
        db.session.flush()

        # === 场次 ===
        sessions = [
            Session(script_id=1, room_id=3, host_id=1, status='待开场'),
            Session(script_id=2, room_id=1, host_id=2, status='待开场'),
            Session(script_id=3, room_id=3, host_id=1, status='进行中'),
            Session(script_id=4, room_id=2, host_id=2, status='已结束', player_count=8),
            Session(script_id=5, room_id=1, host_id=1, status='已结束', player_count=6),
            Session(script_id=1, room_id=3, host_id=2, status='待开场'),
        ]
        db.session.add_all(sessions)
        db.session.flush()

        # === 玩家 ===
        players = [
            Player(nickname='小陈', phone='13900001001', gender='男'),
            Player(nickname='小刘', phone='13900001002', gender='女'),
            Player(nickname='小赵', phone='13900001003', gender='男'),
        ]
        db.session.add_all(players)
        db.session.flush()

        # === 会员 ===
        members = [
            Member(name='陈伟', phone='15800001001', level='金卡会员', balance=500, total_points=1200, gender='男'),
            Member(name='刘芳', phone='15800001002', level='银卡会员', balance=300, total_points=800, gender='女'),
        ]
        db.session.add_all(members)
        db.session.flush()

        # === 预约 ===
        bookings = [
            Booking(session_id=1, player_id=1, player_name='小陈', phone='13900001001', player_num=2, status='已预约'),
            Booking(session_id=1, member_id=1, player_name='陈伟', phone='15800001001', player_num=3, status='已预约'),
            Booking(session_id=2, player_id=2, player_name='小刘', phone='13900001002', player_num=1, status='已预约'),
        ]
        db.session.add_all(bookings)
        db.session.flush()

        # === 排班 ===
        from datetime import date, timedelta
        today = date.today()
        schedules = [
            Schedule(host_id=1, room_id=3, work_date=today, shift='早班', status='已排班'),
            Schedule(host_id=2, room_id=1, work_date=today, shift='午班', status='已签到'),
            Schedule(host_id=1, room_id=3, work_date=today + timedelta(days=1), shift='晚班', status='已排班'),
        ]
        db.session.add_all(schedules)

        # === 结算 ===
        settlements = [
            Settlement(session_id=4, total_amount=1264, discount=64, actual_amount=1200, pay_method='微信', points_earned=1200),
            Settlement(session_id=5, total_amount=648, discount=0, actual_amount=648, pay_method='会员余额', points_earned=648),
        ]
        db.session.add_all(settlements)
        db.session.flush()

        # === 积分流水 ===
        points = [
            Point(member_id=1, change_amount=1000, reason='充值', balance_after=1000),
            Point(member_id=1, change_amount=200, reason='消费获得', balance_after=1200),
            Point(member_id=2, change_amount=800, reason='充值', balance_after=800),
        ]
        db.session.add_all(points)

        # === 评价 ===
        reviews = [
            Review(session_id=4, reviewer_name='陈伟', rating=5, content='DM带得很棒，剧情代入感强！'),
            Review(session_id=5, reviewer_name='小赵', rating=4, content='剧本不错，就是时间稍短了点。'),
        ]
        db.session.add_all(reviews)

        # === 库存 ===
        inventories = [
            Inventory(script_id=1, item_name='年轮道具包', quantity=2, status='正常'),
            Inventory(script_id=3, item_name='病娇音效设备', quantity=1, status='正常'),
            Inventory(script_id=2, item_name='你好信件道具', quantity=3, status='正常'),
            Inventory(script_id=4, item_name='孤城地图', quantity=1, status='损坏'),
            Inventory(script_id=5, item_name='来电手机道具', quantity=2, status='正常'),
        ]
        db.session.add_all(inventories)

        db.session.commit()
        print('✅ 种子数据已插入')
        print('   DM × 3, 房间 × 4, 剧本 × 5, 场次 × 6')
        print('   玩家 × 3, 会员 × 2, 预约 × 3, 排班 × 3')
        print('   结算 × 2, 积分流水 × 3, 评价 × 2, 库存 × 5')


if __name__ == '__main__':
    seed()
