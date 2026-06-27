"""
Host（DM/主持人）模块

提供 DM/主持人的数据访问层封装。
"""

from app.models import Host
from app.extensions import db


class HostRepository:
    """DM/主持人数据访问层"""

    @staticmethod
    def list_all():
        """
        获取所有主持人
        
        Returns:
            list: Host 对象列表
        """
        return Host.query.order_by(Host.created_at.desc()).all()

    @staticmethod
    def get_by_id(host_id):
        """
        根据ID获取主持人
        
        Args:
            host_id: 主持人ID
            
        Returns:
            Host or None
        """
        return Host.query.get(host_id)

    @staticmethod
    def get_by_status(status):
        """
        根据状态获取主持人列表
        
        Args:
            status: 状态值
            
        Returns:
            list: Host 对象列表
        """
        return Host.query.filter_by(status=status).all()

    @staticmethod
    def create(name, phone=None, skill_tags=None, status='在岗'):
        """
        创建主持人
        
        Args:
            name: 姓名
            phone: 手机号
            skill_tags: 擅长标签
            status: 状态
            
        Returns:
            Host: 新创建的主持人对象
        """
        host = Host(
            name=name,
            phone=phone,
            skill_tags=skill_tags,
            status=status
        )
        db.session.add(host)
        db.session.commit()
        return host

    @staticmethod
    def update(host_id, **kwargs):
        """
        更新主持人信息
        
        Args:
            host_id: 主持人ID
            **kwargs: 要更新的字段
            
        Returns:
            Host or None
        """
        host = Host.query.get(host_id)
        if not host:
            return None
        
        for key, value in kwargs.items():
            if hasattr(host, key):
                setattr(host, key, value)
        
        db.session.commit()
        return host

    @staticmethod
    def delete(host_id):
        """
        删除主持人
        
        Args:
            host_id: 主持人ID
            
        Returns:
            bool: 是否成功删除
        """
        host = Host.query.get(host_id)
        if not host:
            return False
        
        db.session.delete(host)
        db.session.commit()
        return True

    @staticmethod
    def toggle_status(host_id):
        """
        切换主持人状态
        
        Args:
            host_id: 主持人ID
            
        Returns:
            Host or None
        """
        host = Host.query.get(host_id)
        if not host:
            return None
        
        # 状态切换逻辑：在岗 -> 休息 -> 在岗
        if host.status == '在岗':
            host.status = '休息'
        elif host.status == '休息':
            host.status = '在岗'
        else:
            host.status = '在岗'
        
        db.session.commit()
        return host
