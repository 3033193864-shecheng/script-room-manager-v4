"""
Room（房间）模块

提供游戏房间的控制层封装。
"""

from flask import request
from app.modules.room.service import RoomService


class RoomController:
    """房间控制器"""

    @staticmethod
    def get_all():
        """
        获取所有房间
        
        Returns:
            list: 房间字典列表
        """
        return RoomService.get_all_rooms()

    @staticmethod
    def get_one(room_id):
        """
        获取单个房间
        
        Args:
            room_id: 房间ID
            
        Returns:
            dict: 房间信息
        """
        return RoomService.get_room_by_id(room_id)

    @staticmethod
    def get_available():
        """
        获取可用房间
        
        Returns:
            list: 房间字典列表
        """
        return RoomService.get_available_rooms()

    @staticmethod
    def create():
        """
        创建房间（从请求表单提取参数）
        
        Returns:
            dict: 新创建的房间信息
        """
        name = request.form.get('name', '').strip()
        room_type = request.form.get('room_type', '剧本杀').strip()
        capacity = request.form.get('capacity', type=int, default=6)
        
        return RoomService.create_room(
            name=name,
            room_type=room_type,
            capacity=capacity
        )

    @staticmethod
    def update(room_id):
        """
        更新房间（从请求表单提取参数）
        
        Args:
            room_id: 房间ID
            
        Returns:
            dict: 更新后的房间信息
        """
        kwargs = {}
        
        name = request.form.get('name')
        if name:
            kwargs['name'] = name.strip()
        
        room_type = request.form.get('room_type')
        if room_type:
            kwargs['room_type'] = room_type.strip()
        
        capacity = request.form.get('capacity', type=int)
        if capacity:
            kwargs['capacity'] = capacity
        
        status = request.form.get('status')
        if status:
            kwargs['status'] = status
        
        return RoomService.update_room(room_id, **kwargs)

    @staticmethod
    def delete(room_id):
        """
        删除房间
        
        Args:
            room_id: 房间ID
        """
        RoomService.delete_room(room_id)

    @staticmethod
    def toggle_status(room_id):
        """
        切换房间状态
        
        Args:
            room_id: 房间ID
            
        Returns:
            dict: 更新后的房间信息
        """
        return RoomService.toggle_room_status(room_id)
