"""
Host（DM/主持人）模块

提供 DM/主持人的业务逻辑层封装。
"""

from app.modules.host.repository import HostRepository
from app.common.exceptions import NotFoundError, ValidationError


class HostService:
    """DM/主持人服务层"""

    @staticmethod
    def get_all_hosts():
        """
        获取所有主持人
        
        Returns:
            list: 主持人字典列表
        """
        hosts = HostRepository.list_all()
        return [host.to_dict() for host in hosts]

    @staticmethod
    def get_host_by_id(host_id):
        """
        获取单个主持人
        
        Args:
            host_id: 主持人ID
            
        Returns:
            dict: 主持人字典
            
        Raises:
            NotFoundError: 主持人不存在
        """
        host = HostRepository.get_by_id(host_id)
        if not host:
            raise NotFoundError('主持人不存在')
        return host.to_dict()

    @staticmethod
    def get_active_hosts():
        """
        获取在职主持人列表
        
        Returns:
            list: 主持人字典列表
        """
        hosts = HostRepository.get_by_status('在岗')
        return [host.to_dict() for host in hosts]

    @staticmethod
    def create_host(name, phone=None, skill_tags=None):
        """
        创建主持人
        
        Args:
            name: 姓名（必填）
            phone: 手机号
            skill_tags: 擅长标签
            
        Returns:
            dict: 新创建的主持人信息
            
        Raises:
            ValidationError: 参数校验失败
        """
        # 参数校验
        if not name or not name.strip():
            raise ValidationError('姓名不能为空')
        
        host = HostRepository.create(
            name=name.strip(),
            phone=phone,
            skill_tags=skill_tags
        )
        return host.to_dict()

    @staticmethod
    def update_host(host_id, **kwargs):
        """
        更新主持人信息
        
        Args:
            host_id: 主持人ID
            **kwargs: 要更新的字段
            
        Returns:
            dict: 更新后的主持人信息
            
        Raises:
            NotFoundError: 主持人不存在
        """
        host = HostRepository.update(host_id, **kwargs)
        if not host:
            raise NotFoundError('主持人不存在')
        return host.to_dict()

    @staticmethod
    def delete_host(host_id):
        """
        删除主持人
        
        Args:
            host_id: 主持人ID
            
        Raises:
            NotFoundError: 主持人不存在
        """
        success = HostRepository.delete(host_id)
        if not success:
            raise NotFoundError('主持人不存在')

    @staticmethod
    def toggle_host_status(host_id):
        """
        切换主持人状态
        
        Args:
            host_id: 主持人ID
            
        Returns:
            dict: 更新后的主持人信息
            
        Raises:
            NotFoundError: 主持人不存在
        """
        host = HostRepository.toggle_status(host_id)
        if not host:
            raise NotFoundError('主持人不存在')
        return host.to_dict()
