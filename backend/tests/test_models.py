"""
模型测试

测试各模型的 to_dict() 方法是否正常工作。
"""

import os
import sys
import unittest

# 确保项目根目录在 Python 路径中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from app.extensions import db
from app.models import (
    Player, Member, Host, Room, Script, Session,
    Booking, Team, Schedule, Review, Inventory,
    Settlement, Point, Statistics
)


class TestModelsToDict(unittest.TestCase):
    """测试各模型的 to_dict() 方法"""

    @classmethod
    def setUpClass(cls):
        """测试类初始化"""
        cls.app = create_app()
        cls.app_context = cls.app.app_context()
        cls.app_context.push()
        
        # 创建测试数据库表
        db.create_all()

    @classmethod
    def tearDownClass(cls):
        """测试类清理"""
        db.session.remove()
        db.drop_all()
        cls.app_context.pop()

    def setUp(self):
        """每个测试方法前执行"""
        db.session.begin_nested()

    def tearDown(self):
        """每个测试方法后执行"""
        db.session.rollback()

    def test_player_to_dict(self):
        """测试 Player.to_dict()"""
        player = Player(
            nickname='测试玩家',
            phone='13900000000',
            gender='男',
            note='测试备注'
        )
        db.session.add(player)
        db.session.commit()

        result = player.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['nickname'], '测试玩家')
        self.assertEqual(result['phone'], '13900000000')
        self.assertEqual(result['gender'], '男')
        self.assertEqual(result['note'], '测试备注')
        self.assertIn('id', result)
        self.assertIn('created_at', result)
        self.assertIn('updated_at', result)

    def test_member_to_dict(self):
        """测试 Member.to_dict()"""
        member = Member(
            name='测试会员',
            phone='13800000000',
            level='金卡会员',
            balance=500.0,
            total_points=1000,
            gender='女'
        )
        db.session.add(member)
        db.session.commit()

        result = member.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['name'], '测试会员')
        self.assertEqual(result['phone'], '13800000000')
        self.assertEqual(result['level'], '金卡会员')
        self.assertEqual(result['balance'], 500.0)
        self.assertEqual(result['total_points'], 1000)
        self.assertEqual(result['gender'], '女')

    def test_host_to_dict(self):
        """测试 Host.to_dict()"""
        host = Host(
            name='测试DM',
            phone='13700000000',
            skill_tags='推理,恐怖',
            status='在岗'
        )
        db.session.add(host)
        db.session.commit()

        result = host.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['name'], '测试DM')
        self.assertEqual(result['phone'], '13700000000')
        self.assertEqual(result['skill_tags'], '推理,恐怖')
        self.assertEqual(result['status'], '在岗')

    def test_room_to_dict(self):
        """测试 Room.to_dict()"""
        room = Room(
            name='测试房间',
            room_type='剧本杀',
            capacity=8,
            status='可用'
        )
        db.session.add(room)
        db.session.commit()

        result = room.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['name'], '测试房间')
        self.assertEqual(result['room_type'], '剧本杀')
        self.assertEqual(result['capacity'], 8)
        self.assertEqual(result['status'], '可用')

    def test_script_to_dict(self):
        """测试 Script.to_dict()"""
        script = Script(
            title='测试剧本',
            script_type='推理',
            player_count='6-8人',
            difficulty='中等',
            duration=240,
            price=128.0
        )
        db.session.add(script)
        db.session.commit()

        result = script.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['title'], '测试剧本')
        self.assertEqual(result['script_type'], '推理')
        self.assertEqual(result['player_count'], '6-8人')
        self.assertEqual(result['difficulty'], '中等')
        self.assertEqual(result['duration'], 240)
        self.assertEqual(result['price'], 128.0)

    def test_session_to_dict(self):
        """测试 Session.to_dict()（含外键关联）"""
        # 创建关联对象
        script = Script(title='剧本A', price=100)
        room = Room(name='房间A', room_type='剧本杀', capacity=6)
        host = Host(name='DM-A')
        db.session.add_all([script, room, host])
        db.session.flush()

        session = Session(
            script_id=script.id,
            room_id=room.id,
            host_id=host.id,
            status='待开场',
            player_count=5
        )
        db.session.add(session)
        db.session.commit()

        result = session.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['script_id'], script.id)
        self.assertEqual(result['script_title'], '剧本A')  # 外键返回名称
        self.assertEqual(result['room_id'], room.id)
        self.assertEqual(result['room_name'], '房间A')
        self.assertEqual(result['host_id'], host.id)
        self.assertEqual(result['host_name'], 'DM-A')
        self.assertEqual(result['status'], '待开场')
        self.assertEqual(result['player_count'], 5)

    def test_booking_to_dict(self):
        """测试 Booking.to_dict()"""
        # 创建关联对象
        script = Script(title='剧本B', price=100)
        room = Room(name='房间B', room_type='剧本杀', capacity=6)
        host = Host(name='DM-B')
        db.session.add_all([script, room, host])
        db.session.flush()

        session = Session(
            script_id=script.id,
            room_id=room.id,
            host_id=host.id,
            status='待开场'
        )
        player = Player(nickname='玩家A', phone='13600000000')
        db.session.add_all([session, player])
        db.session.commit()

        booking = Booking(
            session_id=session.id,
            player_id=player.id,
            player_name='玩家A',
            phone='13600000000',
            player_num=2,
            status='已预约'
        )
        db.session.add(booking)
        db.session.commit()

        result = booking.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['player_name'], '玩家A')
        self.assertEqual(result['phone'], '13600000000')
        self.assertEqual(result['player_num'], 2)
        self.assertEqual(result['status'], '已预约')
        self.assertIn('session_info', result)

    def test_team_to_dict(self):
        """测试 Team.to_dict()"""
        # 创建关联对象
        script = Script(title='剧本C', price=100)
        room = Room(name='房间C', room_type='剧本杀', capacity=6)
        host = Host(name='DM-C')
        db.session.add_all([script, room, host])
        db.session.flush()

        session = Session(
            script_id=script.id,
            room_id=room.id,
            host_id=host.id
        )
        db.session.add(session)
        db.session.commit()

        team = Team(
            session_id=session.id,
            leader_name='队长A',
            target_num=6,
            current_num=3,
            status='招募中'
        )
        db.session.add(team)
        db.session.commit()

        result = team.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['leader_name'], '队长A')
        self.assertEqual(result['target_num'], 6)
        self.assertEqual(result['current_num'], 3)
        self.assertEqual(result['status'], '招募中')
        self.assertEqual(result['script_title'], '剧本C')

    def test_schedule_to_dict(self):
        """测试 Schedule.to_dict()"""
        from datetime import date
        
        host = Host(name='DM-D')
        room = Room(name='房间D', room_type='剧本杀', capacity=6)
        db.session.add_all([host, room])
        db.session.flush()

        schedule = Schedule(
            host_id=host.id,
            room_id=room.id,
            work_date=date(2024, 1, 15),
            shift='早班',
            status='已排班'
        )
        db.session.add(schedule)
        db.session.commit()

        result = schedule.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['host_name'], 'DM-D')
        self.assertEqual(result['room_name'], '房间D')
        self.assertEqual(result['work_date'], '2024-01-15')
        self.assertEqual(result['shift'], '早班')
        self.assertEqual(result['status'], '已排班')

    def test_review_to_dict(self):
        """测试 Review.to_dict()"""
        script = Script(title='剧本E', price=100)
        room = Room(name='房间E', room_type='剧本杀', capacity=6)
        host = Host(name='DM-E')
        db.session.add_all([script, room, host])
        db.session.flush()

        session = Session(
            script_id=script.id,
            room_id=room.id,
            host_id=host.id
        )
        db.session.add(session)
        db.session.commit()

        review = Review(
            session_id=session.id,
            reviewer_name='评价者A',
            rating=5,
            content='很好玩！'
        )
        db.session.add(review)
        db.session.commit()

        result = review.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['reviewer_name'], '评价者A')
        self.assertEqual(result['rating'], 5)
        self.assertEqual(result['content'], '很好玩！')
        self.assertEqual(result['script_title'], '剧本E')

    def test_inventory_to_dict(self):
        """测试 Inventory.to_dict()"""
        script = Script(title='剧本F', price=100)
        db.session.add(script)
        db.session.commit()

        inventory = Inventory(
            script_id=script.id,
            item_name='测试道具',
            quantity=5,
            status='正常'
        )
        db.session.add(inventory)
        db.session.commit()

        result = inventory.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['item_name'], '测试道具')
        self.assertEqual(result['quantity'], 5)
        self.assertEqual(result['status'], '正常')
        self.assertEqual(result['script_title'], '剧本F')

    def test_settlement_to_dict(self):
        """测试 Settlement.to_dict()"""
        script = Script(title='剧本G', price=100)
        room = Room(name='房间G', room_type='剧本杀', capacity=6)
        host = Host(name='DM-G')
        db.session.add_all([script, room, host])
        db.session.flush()

        session = Session(
            script_id=script.id,
            room_id=room.id,
            host_id=host.id
        )
        db.session.add(session)
        db.session.commit()

        settlement = Settlement(
            session_id=session.id,
            total_amount=500.0,
            discount=50.0,
            actual_amount=450.0,
            pay_method='微信',
            points_earned=450,
            note='测试结算'
        )
        db.session.add(settlement)
        db.session.commit()

        result = settlement.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['total_amount'], 500.0)
        self.assertEqual(result['discount'], 50.0)
        self.assertEqual(result['actual_amount'], 450.0)
        self.assertEqual(result['pay_method'], '微信')
        self.assertEqual(result['points_earned'], 450)
        self.assertEqual(result['script_title'], '剧本G')
        self.assertEqual(result['host_name'], 'DM-G')

    def test_point_to_dict(self):
        """测试 Point.to_dict()"""
        member = Member(name='会员A', phone='13500000000')
        db.session.add(member)
        db.session.commit()

        point = Point(
            member_id=member.id,
            change_amount=100,
            reason='消费获得',
            balance_after=1100
        )
        db.session.add(point)
        db.session.commit()

        result = point.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['change_amount'], 100)
        self.assertEqual(result['reason'], '消费获得')
        self.assertEqual(result['balance_after'], 1100)
        self.assertEqual(result['member_name'], '会员A')

    def test_statistics_to_dict(self):
        """测试 Statistics.to_dict()"""
        from datetime import date
        
        stat = Statistics(
            stat_date=date(2024, 1, 15),
            session_count=10,
            player_count=50,
            total_revenue=5000.0,
            avg_per_player=100.0
        )
        db.session.add(stat)
        db.session.commit()

        result = stat.to_dict()
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['stat_date'], '2024-01-15')
        self.assertEqual(result['session_count'], 10)
        self.assertEqual(result['player_count'], 50)
        self.assertEqual(result['total_revenue'], 5000.0)
        self.assertEqual(result['avg_per_player'], 100.0)


if __name__ == '__main__':
    unittest.main()
