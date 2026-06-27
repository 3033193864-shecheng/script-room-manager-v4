"""
Carpool（拼车）模块

提供拼车的控制层封装。
"""

from flask import request
from app.modules.carpool.service import CarpoolService


class CarpoolController:
    """拼车控制器"""

    @staticmethod
    def get_all():
        """获取所有拼车"""
        return CarpoolService.get_all_teams()

    @staticmethod
    def get_one(team_id):
        """获取单个拼车"""
        return CarpoolService.get_team_by_id(team_id)

    @staticmethod
    def get_by_session():
        """获取场次拼车"""
        session_id = request.args.get('session_id', type=int)
        if session_id:
            return CarpoolService.get_teams_by_session(session_id)
        return []

    @staticmethod
    def create():
        """创建拼车"""
        return CarpoolService.create_team(
            session_id=request.form.get('session_id', type=int),
            leader_name=request.form.get('leader_name', '').strip(),
            target_num=request.form.get('target_num', type=int, default=6)
        )

    @staticmethod
    def join(team_id):
        """加入拼车"""
        return CarpoolService.join_team(
            team_id=team_id,
            player_name=request.form.get('player_name', '').strip(),
            phone=request.form.get('phone', '').strip(),
            join_num=request.form.get('join_num', type=int, default=1)
        )

    @staticmethod
    def close(team_id):
        """结束拼车"""
        return CarpoolService.close_team(team_id)

    @staticmethod
    def delete(team_id):
        """删除拼车"""
        CarpoolService.delete_team(team_id)
