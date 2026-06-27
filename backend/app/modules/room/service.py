"""
Room（房间）模块

提供游戏房间的业务逻辑层封装。
"""

from app.modules.room.repository import RoomRepository
from app.common.exceptions import NotFoundError, ValidationError


class RoomService:
    """房间服务层"""

    @staticmethod
    def get_all_rooms():
        """
        获取所有房间
        
        Returns:
            list: 房间字典列表
        """
        rooms = RoomRepository.list_all()
        return [room.to_dict() for room in rooms]

    @staticmethod
    def get_room_by_id(room_id):
        """
        获取单个房间
        
        Args:
            room_id: 房间ID
            
        Returns:
            dict: 房间字典
            
        Raises:
            NotFoundError: 房间不存在
        """
        room = RoomRepository.get_by_id(room_id)
        if not room:
            raise NotFoundError('房间不存在')
        return room.to_dict()

    @staticmethod
    def get_available_rooms():
        """
        获取可用房间列表
        
        Returns:
            list: 房间字典列表
        """
        rooms = RoomRepository.get_by_status('可用')
        return [room.to_dict() for room in rooms]

    @staticmethod
    def create_room(name, room_type='剧本杀', capacity=6):
        """
        创建房间
        
        Args:
            name: 房间名
            room_type: 类型
            capacity: 容纳人数
            
        Returns:
            dict: 新创建的房间信息
            
        Raises:
            ValidationError: 参数校验失败
        """
        # 参数校验
        if not name or not name.strip():
            raise ValidationError('房间名不能为空')
        
        if capacity < 1:
            raise ValidationError('容纳人数必须大于0')
        
        room = RoomRepository.create(
            name=name.strip(),
            room_type=room_type,
            capacity=capacity
        )
        return room.to_dict()

    @staticmethod
    def update_room(room_id, **kwargs):
        """
        更新房间信息
        
        Args:
            room_id: 房间ID
            **kwargs: 要更新的字段
            
        Returns:
            dict: 更新后的房间信息
            
        Raises:
            NotFoundError: 房间不存在
        """
        room = RoomRepository.update(room_id, **kwargs)
        if not room:
            raise NotFoundError('房间不存在')
        return room.to_dict()

    @staticmethod
    def delete_room(room_id):
        """
        删除房间
        
        Args:
            room_id: 房间ID
            
        Raises:
            NotFoundError: 房间不存在
        """
        success = RoomRepository.delete(room_id)
        if not success:
            raise NotFoundError('房间不存在')

    @staticmethod
    def toggle_room_status(room_id):
        """
        切换房间状态
        
        Args:
            room_id: 房间ID
            
        Returns:
            dict: 更新后的房间信息
            
        Raises:
            NotFoundError: 房间不存在
        """
        room = RoomRepository.toggle_status(room_id)
        if not room:
            raise NotFoundError('房间不存在')
        return room.to_dict()
