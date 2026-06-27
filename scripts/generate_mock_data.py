"""
生成模拟数据（比 init_db.py 更大量的测试数据）

用法:
    # 从项目根目录运行
    python scripts/generate_mock_data.py [--count 100]
    # 或从 backend 目录运行
    cd backend && python scripts/generate_mock_data.py [--count 100]
"""

import sys
import os
import random
import argparse
from datetime import datetime, date, timedelta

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

# 剧本池
SCRIPT_TEMPLATES = [
    ('年轮', '推理', '5-7人', '中等', 240, 128),
    ('你好', '情感', '6-8人', '简单', 300, 148),
    ('病娇男孩的精分日记', '恐怖', '6人', '困难', 240, 138),
    ('孤城', '阵营', '7-9人', '中等', 300, 158),
    ('来电', '推理', '6人', '简单', 180, 108),
    ('第七嫌疑人', '推理', '6-7人', '困难', 300, 168),
    ('愿我如星君如月', '情感', '4-5人', '简单', 180, 98),
    ('大山深处的钟声', '恐怖', '5-6人', '中等', 240, 128),
    ('聊斋', '情感', '6-8人', '中等', 300, 138),
    ('白日孤灯', '推理', '5-6人', '中等', 240, 118),
    ('安生', '情感', '6人', '简单', 180, 108),
    ('古木吟', '阵营', '6-8人', '困难', 300, 158),
    ('漓川怪谈簿', '恐怖', '7人', '中等', 240, 138),
    ('声声慢', '情感', '4人', '简单', 180, 88),
    ('无双', '推理', '7-8人', '困难', 300, 168),
]

# 姓氏和名字池
SURNAMES = list('赵钱孙李周吴郑王冯陈褚卫蒋沈韩杨朱秦尤许何吕施张孔曹严华金魏陶姜')
GIVEN_NAMES = ['伟', '芳', '娜', '敏', '静', '强', '磊', '洋', '勇', '军',
               '杰', '丽', '超', '明', '华', '建华', '志强', '秀英', '桂英', '玉兰']
NICKNAMES = ['小陈', '小刘', '小赵', '阿杰', '大壮', '小花', '阿明', '小雪',
             '小美', '阿豪', '小天', '乐哥', '阿华', '小云', '小飞']


def random_phone():
    """生成随机手机号"""
    prefixes = ['138', '139', '158', '159', '188', '187', '136', '137']
    return random.choice(prefixes) + ''.join([str(random.randint(0, 9)) for _ in range(8)])


def random_name():
    return random.choice(SURNAMES) + random.choice(GIVEN_NAMES)


def generate(count=50):
    with flask_app.app_context():
        db.drop_all()
        db.create_all()
        print(f'正在生成 {count} 条规模的测试数据...')

        # DM
        hosts = []
        for i in range(max(5, count // 20)):
            h = Host(
                name=random_name(),
                phone=random_phone(),
                skill_tags=random.choice(['推理,恐怖', '情感,阵营', '密室,推理', '恐怖,推理', '情感,推理']),
                status=random.choice(['在岗', '在岗', '在岗', '休息']),
            )
            hosts.append(h)
        db.session.add_all(hosts)
        db.session.flush()

        # 房间
        rooms = []
        room_names = ['密室A', '密室B', '密室C', '剧本1号房', '剧本2号房', '剧本3号房', 'VIP房']
        for i, rn in enumerate(room_names):
            r = Room(
                name=rn,
                room_type='密室' if '密室' in rn else '剧本杀',
                capacity=random.randint(4, 10),
                status=random.choice(['可用', '可用', '可用', '维护中']),
            )
            rooms.append(r)
        db.session.add_all(rooms)
        db.session.flush()

        # 剧本
        scripts = []
        for tpl in SCRIPT_TEMPLATES:
            s = Script(title=tpl[0], script_type=tpl[1], player_count=tpl[2],
                       difficulty=tpl[3], duration=tpl[4], price=tpl[5])
            scripts.append(s)
        db.session.add_all(scripts)
        db.session.flush()

        # 会员
        members = []
        for i in range(max(10, count // 5)):
            m = Member(
                name=random_name(),
                phone=random_phone(),
                level=random.choice(['普通会员', '银卡会员', '金卡会员', '钻石会员']),
                balance=round(random.uniform(0, 2000), 2),
                total_points=random.randint(0, 5000),
                gender=random.choice(['男', '女']),
            )
            members.append(m)
        db.session.add_all(members)
        db.session.flush()

        # 玩家
        players = []
        for i in range(max(20, count)):
            p = Player(
                nickname=random.choice(NICKNAMES) + str(random.randint(1, 99)),
                phone=random_phone(),
                gender=random.choice(['男', '女']),
            )
            players.append(p)
        db.session.add_all(players)
        db.session.flush()

        # 场次
        sessions = []
        today = date.today()
        for i in range(count):
            d = today - timedelta(days=random.randint(-7, 14))
            status = random.choice(['待开场', '待开场', '进行中', '已结束', '已结束'])
            s = Session(
                script_id=random.choice(scripts).id,
                room_id=random.choice(rooms).id,
                host_id=random.choice(hosts).id,
                status=status,
                player_count=random.randint(4, 9) if status == '已结束' else 0,
            )
            sessions.append(s)
        db.session.add_all(sessions)
        db.session.flush()

        # 预约
        bookings = []
        for s in sessions:
            if random.random() < 0.6:
                for _ in range(random.randint(1, 3)):
                    b = Booking(
                        session_id=s.id,
                        player_id=random.choice(players).id,
                        member_id=random.choice(members).id if random.random() < 0.3 else None,
                        player_name=random_name(),
                        phone=random_phone(),
                        player_num=random.randint(1, 3),
                        status=random.choice(['已预约', '已到场', '已取消']),
                    )
                    bookings.append(b)
        db.session.add_all(bookings)
        db.session.flush()

        # 排班
        for d_offset in range(-7, 15):
            d = today + timedelta(days=d_offset)
            for h in random.sample(hosts, min(3, len(hosts))):
                sch = Schedule(
                    host_id=h.id,
                    room_id=random.choice(rooms).id,
                    work_date=d,
                    shift=random.choice(['早班', '午班', '晚班']),
                    status=random.choice(['已排班', '已签到', '已完成']),
                )
                db.session.add(sch)

        # 结算
        for s in sessions:
            if s.status == '已结束' and random.random() < 0.8:
                total = round(random.uniform(200, 2000), 2)
                discount = round(random.uniform(0, total * 0.1), 2)
                st = Settlement(
                    session_id=s.id,
                    total_amount=total,
                    discount=discount,
                    actual_amount=round(total - discount, 2),
                    pay_method=random.choice(['微信', '支付宝', '现金', '会员余额']),
                    points_earned=int(total - discount),
                )
                db.session.add(st)

        # 评价
        for s in sessions:
            if s.status == '已结束' and random.random() < 0.5:
                rv = Review(
                    session_id=s.id,
                    reviewer_name=random_name(),
                    rating=random.randint(3, 5),
                    content=random.choice([
                        'DM很专业，体验很棒！',
                        '剧本逻辑不错，推荐',
                        '氛围很好，下次再来',
                        '时间稍长，但总体满意',
                        '服务态度好',
                    ]),
                )
                db.session.add(rv)

        # 库存
        for scr in scripts:
            inv = Inventory(
                script_id=scr.id,
                item_name=scr.title + '道具包',
                quantity=random.randint(1, 5),
                status=random.choice(['正常', '正常', '正常', '损坏']),
            )
            db.session.add(inv)

        # 积分流水
        for m in members:
            balance = 0
            for _ in range(random.randint(1, 5)):
                change = random.randint(50, 500)
                balance += change
                pt = Point(
                    member_id=m.id,
                    change_amount=change,
                    reason=random.choice(['充值', '消费获得', '签到', '手动调整']),
                    balance_after=balance,
                )
                db.session.add(pt)

        db.session.commit()
        print(f'✅ 已生成测试数据:')
        print(f'   DM × {len(hosts)}, 房间 × {len(rooms)}, 剧本 × {len(scripts)}')
        print(f'   会员 × {len(members)}, 玩家 × {len(players)}, 场次 × {len(sessions)}')
        print(f'   预约 × {len(bookings)}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='生成模拟数据')
    parser.add_argument('--count', type=int, default=50, help='数据规模(场次数量)')
    args = parser.parse_args()
    generate(args.count)
