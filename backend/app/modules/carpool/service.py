"""
Carpool（拼车）模块

提供拼车组队的业务逻辑层封装。
"""

from app.modules.carpool.repository import CarpoolRepository
from app.common.exceptions import NotFoundError, ValidationError


class CarpoolService:
    """拼车服务层"""

    @staticmethod
    def get_all_teams():
        """获取所有拼车"""
        teams = CarpoolRepository.list_all()
        return [t.to_dict() for t in teams]

    @staticmethod
    def get_team_by_id(team_id):
        """获取单个拼车"""
        team = CarpoolRepository.get_by_id(team_id)
        if not team:
            raise NotFoundError('拼车不存在')
        return team.to_dict()

    @staticmethod
    def get_teams_by_session(session_id):
        """获取场次的拼车列表"""
        teams = CarpoolRepository.get_by_session(session_id)
        return [t.to_dict() for t in teams]

    @staticmethod
    def create_team(session_id, leader_name, target_num):
        """创建拼车"""
        if not session_id:
            raise ValidationError('场次ID不能为空')
        if not leader_name or not leader_name.strip():
            raise ValidationError('队长姓名不能为空')
        if not target_num or target_num < 2:
            raise ValidationError('目标人数必须大于等于2')
        
        team = CarpoolRepository.create(
            session_id=session_id,
            leader_name=leader_name.strip(),
            target_num=target_num,
            current_num=1  # 队长自己算1人
        )
        return team.to_dict()

    @staticmethod
    def join_team(team_id, player_name, phone, join_num=1):
        """加入拼车"""
        if not player_name or not player_name.strip():
            raise ValidationError('姓名不能为空')
        if not phone or not phone.strip():
            raise ValidationError('手机号不能为空')
        if join_num < 1:
            raise ValidationError('加入人数必须大于0')
        
        team = CarpoolRepository.add_member(
            team_id=team_id,
            player_name=player_name.strip(),
            phone=phone.strip(),
            join_num=join_num
        )
        if not team:
            raise NotFoundError('拼车不存在')
        return team.to_dict()

    @staticmethod
    def close_team(team_id):
        """结束拼车"""
        team = CarpoolRepository.close(team_id)
        if not team:
            raise NotFoundError('拼车不存在')
        return team.to_dict()

    @staticmethod
    def delete_team(team_id):
        """删除拼车"""
        success = CarpoolRepository.delete(team_id)
        if not success:
            raise NotFoundError('拼车不存在')
