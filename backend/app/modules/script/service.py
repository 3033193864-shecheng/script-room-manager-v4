"""
Script（剧本）模块

提供剧本/密室主题的业务逻辑层封装。
"""

from app.modules.script.repository import ScriptRepository
from app.common.exceptions import NotFoundError, ValidationError


class ScriptService:
    """剧本服务层"""

    @staticmethod
    def get_all_scripts():
        """获取所有剧本"""
        scripts = ScriptRepository.list_all()
        return [s.to_dict() for s in scripts]

    @staticmethod
    def get_script_by_id(script_id):
        """获取单个剧本"""
        script = ScriptRepository.get_by_id(script_id)
        if not script:
            raise NotFoundError('剧本不存在')
        return script.to_dict()

    @staticmethod
    def get_scripts_by_type(script_type):
        """按类型获取剧本"""
        scripts = ScriptRepository.get_by_type(script_type)
        return [s.to_dict() for s in scripts]

    @staticmethod
    def search_scripts(keyword):
        """搜索剧本"""
        scripts = ScriptRepository.search(keyword)
        return [s.to_dict() for s in scripts]

    @staticmethod
    def create_script(**kwargs):
        """创建剧本"""
        title = kwargs.get('title')
        if not title or not title.strip():
            raise ValidationError('剧本名不能为空')
        
        script = ScriptRepository.create(**kwargs)
        return script.to_dict()

    @staticmethod
    def update_script(script_id, **kwargs):
        """更新剧本"""
        script = ScriptRepository.update(script_id, **kwargs)
        if not script:
            raise NotFoundError('剧本不存在')
        return script.to_dict()

    @staticmethod
    def delete_script(script_id):
        """删除剧本"""
        success = ScriptRepository.delete(script_id)
        if not success:
            raise NotFoundError('剧本不存在')
