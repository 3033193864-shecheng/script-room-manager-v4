"""
Host（DM/主持人）模块

提供 DM/主持人的控制层封装，负责参数校验和结果组装。
"""

from flask import request
from app.modules.host.service import HostService
from app.common.exceptions import ValidationError


class HostController:
    """DM/主持人控制器"""

    @staticmethod
    def get_all():
        """
        获取所有主持人
        
        Returns:
            list: 主持人字典列表
        """
        return HostService.get_all_hosts()

    @staticmethod
    def get_one(host_id):
        """
        获取单个主持人
        
        Args:
            host_id: 主持人ID
            
        Returns:
            dict: 主持人信息
        """
        return HostService.get_host_by_id(host_id)

    @staticmethod
    def get_active():
        """
        获取在职主持人
        
        Returns:
            list: 主持人字典列表
        """
        return HostService.get_active_hosts()

    @staticmethod
    def create():
        """
        创建主持人（从请求表单提取参数）
        
        Returns:
            dict: 新创建的主持人信息
        """
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip() or None
        skill_tags = request.form.get('skill_tags', '').strip() or None
        
        return HostService.create_host(
            name=name,
            phone=phone,
            skill_tags=skill_tags
        )

    @staticmethod
    def update(host_id):
        """
        更新主持人（从请求表单提取参数）
        
        Args:
            host_id: 主持人ID
            
        Returns:
            dict: 更新后的主持人信息
        """
        # 提取可选字段
        kwargs = {}
        
        name = request.form.get('name')
        if name:
            kwargs['name'] = name.strip()
        
        phone = request.form.get('phone')
        if phone is not None:
            kwargs['phone'] = phone.strip() or None
        
        skill_tags = request.form.get('skill_tags')
        if skill_tags is not None:
            kwargs['skill_tags'] = skill_tags.strip() or None
        
        status = request.form.get('status')
        if status:
            kwargs['status'] = status
        
        return HostService.update_host(host_id, **kwargs)

    @staticmethod
    def delete(host_id):
        """
        删除主持人
        
        Args:
            host_id: 主持人ID
        """
        HostService.delete_host(host_id)

    @staticmethod
    def toggle_status(host_id):
        """
        切换主持人状态
        
        Args:
            host_id: 主持人ID
            
        Returns:
            dict: 更新后的主持人信息
        """
        return HostService.toggle_host_status(host_id)
