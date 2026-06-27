"""
Script（剧本）模块

提供剧本的控制层封装。
"""

from flask import request
from app.modules.script.service import ScriptService


class ScriptController:
    """剧本控制器"""

    @staticmethod
    def get_all():
        """获取所有剧本"""
        return ScriptService.get_all_scripts()

    @staticmethod
    def get_one(script_id):
        """获取单个剧本"""
        return ScriptService.get_script_by_id(script_id)

    @staticmethod
    def get_by_type():
        """按类型获取剧本"""
        script_type = request.args.get('type', '')
        return ScriptService.get_scripts_by_type(script_type)

    @staticmethod
    def search():
        """搜索剧本"""
        keyword = request.args.get('keyword', '')
        return ScriptService.search_scripts(keyword)

    @staticmethod
    def create():
        """创建剧本"""
        return ScriptService.create_script(
            title=request.form.get('title', '').strip(),
            script_type=request.form.get('script_type', '').strip() or None,
            player_count=request.form.get('player_count', '').strip() or None,
            difficulty=request.form.get('difficulty', '').strip() or None,
            duration=request.form.get('duration', type=int) or None,
            price=request.form.get('price', type=float, default=0)
        )

    @staticmethod
    def update(script_id):
        """更新剧本"""
        kwargs = {}
        for field in ['title', 'script_type', 'player_count', 'difficulty']:
            val = request.form.get(field)
            if val:
                kwargs[field] = val.strip()
        
        duration = request.form.get('duration', type=int)
        if duration:
            kwargs['duration'] = duration
        
        price = request.form.get('price', type=float)
        if price is not None:
            kwargs['price'] = price
        
        return ScriptService.update_script(script_id, **kwargs)

    @staticmethod
    def delete(script_id):
        """删除剧本"""
        ScriptService.delete_script(script_id)
