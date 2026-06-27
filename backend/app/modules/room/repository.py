"""
Room（房间）模块

提供游戏房间的数据访问层封装。
"""

from app.models import Room
from app.extensions import db


class RoomRepository:
    """房间数据访问层"""

    @staticmethod
    def list_all():
        """
        获取所有房间
        
        Returns:
            list: Room 对象列表
        """
        return Room.query.order_by(Room.created_at.desc()).all()

    @staticmethod
    def get_by_id(room_id):
        """
        根据ID获取房间
        
        Args:
            room_id: 房间ID
            
        Returns:
            Room or None
        """
        return Room.query.get(room_id)

    @staticmethod
    def get_by_status(status):
        """
        根据状态获取房间列表
        
        Args:
            status: 状态值
            
        Returns:
            list: Room 对象列表
        """
        return Room.query.filter_by(status=status).all()

    @staticmethod
    def get_by_type(room_type):
        """
        根据类型获取房间列表
        
        Args:
            room_type: 房间类型
            
        Returns:
            list: Room 对象列表
        """
        return Room.query.filter_by(room_type=room_type).all()

    @staticmethod
    def create(name, room_type='剧本杀', capacity=6, status='可用'):
        """
        创建房间
        
        Args:
            name: 房间名
            room_type: 类型
            capacity: 容纳人数
            status: 状态
            
        Returns:
            Room: 新创建的房间对象
        """
        room = Room(
            name=name,
            room_type=room_type,
            capacity=capacity,
            status=status
        )
        db.session.add(room)
        db.session.commit()
        return room

    @staticmethod
    def update(room_id, **kwargs):
        """
        更新房间信息
        
        Args:
            room_id: 房间ID
            **kwargs: 要更新的字段
            
        Returns:
            Room or None
        """
        room = Room.query.get(room_id)
        if not room:
            return None
        
        for key, value in kwargs.items():
            if hasattr(room, key):
                setattr(room, key, value)
        
        db.session.commit()
        return room

    @staticmethod
    def delete(room_id):
        """
        删除房间
        
        Args:
            room_id: 房间ID
            
        Returns:
            bool: 是否成功删除
        """
        room = Room.query.get(room_id)
        if not room:
            return False
        
        db.session.delete(room)
        db.session.commit()
        return True

    @staticmethod
    def toggle_status(room_id):
        """
        切换房间状态
        
        Args:
            room_id: 房间ID
            
        Returns:
            Room or None
        """
        room = Room.query.get(room_id)
        if not room:
            return None
        
        # 状态切换逻辑：可用 <-> 维护中
        if room.status == '可用':
            room.status = '维护中'
        else:
            room.status = '可用'
        
        db.session.commit()
        return room
