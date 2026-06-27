"""
路由测试

使用 Flask test client 测试主要路由。
"""

import os
import sys
import unittest

# 确保项目根目录在 Python 路径中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from app.extensions import db


class TestRoutes(unittest.TestCase):
    """测试主要路由"""

    @classmethod
    def setUpClass(cls):
        """测试类初始化"""
        cls.app = create_app()
        cls.client = cls.app.test_client()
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

    def test_index_route(self):
        """测试首页路由"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'\xe5\x89\xa7\xe6\x9c\xac\xe6\x9d\x80', response.data)  # 剧本杀

    def test_host_routes(self):
        """测试 DM 管理相关路由"""
        # 列表页
        response = self.client.get('/host/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/host/create')
        self.assertEqual(response.status_code, 200)

    def test_room_routes(self):
        """测试房间管理相关路由"""
        # 列表页
        response = self.client.get('/room/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/room/create')
        self.assertEqual(response.status_code, 200)

    def test_script_routes(self):
        """测试剧本管理相关路由"""
        # 列表页
        response = self.client.get('/script/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/script/create')
        self.assertEqual(response.status_code, 200)

    def test_member_routes(self):
        """测试会员管理相关路由"""
        # 列表页
        response = self.client.get('/member/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/member/create')
        self.assertEqual(response.status_code, 200)

    def test_booking_routes(self):
        """测试预约管理相关路由"""
        # 列表页
        response = self.client.get('/booking/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/booking/create')
        self.assertEqual(response.status_code, 200)

    def test_session_routes(self):
        """测试场次运营相关路由"""
        # 列表页
        response = self.client.get('/session/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/session/create')
        self.assertEqual(response.status_code, 200)

    def test_schedule_routes(self):
        """测试排班管理相关路由"""
        # 列表页
        response = self.client.get('/schedule/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/schedule/create')
        self.assertEqual(response.status_code, 200)

    def test_carpool_routes(self):
        """测试拼车组队相关路由"""
        # 列表页
        response = self.client.get('/carpool/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/carpool/create')
        self.assertEqual(response.status_code, 200)

    def test_settlement_routes(self):
        """测试结算管理相关路由"""
        # 列表页
        response = self.client.get('/settlement/')
        self.assertEqual(response.status_code, 200)

    def test_review_routes(self):
        """测试评价管理相关路由"""
        # 列表页
        response = self.client.get('/review/')
        self.assertEqual(response.status_code, 200)

    def test_inventory_routes(self):
        """测试库存管理相关路由"""
        # 列表页
        response = self.client.get('/inventory/')
        self.assertEqual(response.status_code, 200)
        
        # 创建页
        response = self.client.get('/inventory/create')
        self.assertEqual(response.status_code, 200)

    def test_statistics_routes(self):
        """测试统计相关路由"""
        # 概览页
        response = self.client.get('/statistics/')
        self.assertEqual(response.status_code, 200)
        
        # 结算明细
        response = self.client.get('/statistics/settlements')
        self.assertEqual(response.status_code, 200)

    def test_auth_routes(self):
        """测试认证相关路由"""
        # 登录页
        response = self.client.get('/auth/login')
        self.assertEqual(response.status_code, 200)
        
        # 登出
        response = self.client.get('/auth/logout')
        self.assertEqual(response.status_code, 302)  # 重定向

    def test_404_error(self):
        """测试 404 错误处理"""
        response = self.client.get('/non-existent-page')
        self.assertEqual(response.status_code, 404)


class TestCRUDOperations(unittest.TestCase):
    """测试 CRUD 操作"""

    @classmethod
    def setUpClass(cls):
        """测试类初始化"""
        cls.app = create_app()
        cls.client = cls.app.test_client()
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

    def test_create_host(self):
        """测试创建 DM"""
        response = self.client.post('/host/create', data={
            'name': '测试DM',
            'phone': '13700000000',
            'skill_tags': '推理'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'\xe6\xb7\xbb\xe5\x8a\xa0\xe6\x88\x90\xe5\x8a\x9f', response.data)  # 添加成功

    def test_create_room(self):
        """测试创建房间"""
        response = self.client.post('/room/create', data={
            'name': '测试房间',
            'room_type': '剧本杀',
            'capacity': 8
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)

    def test_create_script(self):
        """测试创建剧本"""
        response = self.client.post('/script/create', data={
            'title': '测试剧本',
            'script_type': '推理',
            'player_count': '6-8人',
            'difficulty': '中等',
            'duration': 240,
            'price': 128
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)

    def test_create_member(self):
        """测试创建会员"""
        response = self.client.post('/member/create', data={
            'name': '测试会员',
            'phone': '13800000000',
            'gender': '男',
            'level': '普通会员'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)

    def test_login(self):
        """测试登录功能"""
        response = self.client.post('/auth/login', data={
            'username': 'admin',
            'password': 'admin123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'\xe7\x99\xbb\xe5\xbd\x95', response.data)  # 登录


if __name__ == '__main__':
    unittest.main()
