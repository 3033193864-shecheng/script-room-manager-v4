"""
Carpool（拼车）模块

提供拼车组队的数据访问层封装。
"""

from app.models import Team, Booking, Player
from app.extensions import db


class CarpoolRepository:
    """拼车数据访问层"""

    @staticmethod
    def list_all():
        """获取所有拼车（排除已结束的）"""
        return Team.query.filter(Team.status != '已结束').order_by(Team.created_at.desc()).all()

    @staticmethod
    def get_by_id(team_id):
        """根据ID获取拼车"""
        return Team.query.get(team_id)

    @staticmethod
    def get_by_session(session_id):
        """根据场次获取拼车"""
        return Team.query.filter_by(session_id=session_id).all()

    @staticmethod
    def get_by_status(status):
        """根据状态获取拼车"""
        return Team.query.filter_by(status=status).order_by(Team.created_at.desc()).all()

    @staticmethod
    def create(session_id, leader_name, target_num, current_num=1, status='招募中'):
        """创建拼车"""
        team = Team(
            session_id=session_id,
            leader_name=leader_name,
            target_num=target_num,
            current_num=current_num,
            status=status
        )
        db.session.add(team)
        db.session.commit()
        return team

    @staticmethod
    def update(team_id, **kwargs):
        """更新拼车"""
        team = Team.query.get(team_id)
        if not team:
            return None
        for key, value in kwargs.items():
            if hasattr(team, key):
                setattr(team, key, value)
        db.session.commit()
        return team

    @staticmethod
    def add_member(team_id, player_name, phone, join_num=1):
        """添加成员"""
        team = Team.query.get(team_id)
        if not team:
            return None
        
        # 查找或创建玩家
        player = Player.query.filter_by(phone=phone).first()
        if not player:
            player = Player(nickname=player_name, phone=phone)
            db.session.add(player)
            db.session.flush()
        
        # 创建预约
        booking = Booking(
            session_id=team.session_id,
            player_id=player.id,
            team_id=team.id,
            player_name=player_name,
            phone=phone,
            player_num=join_num,
            status='已预约'
        )
        db.session.add(booking)
        
        # 更新队伍人数
        team.current_num += join_num
        if team.current_num >= team.target_num:
            team.status = '已满员'
        
        db.session.commit()
        return team

    @staticmethod
    def close(team_id):
        """结束拼车"""
        team = Team.query.get(team_id)
        if not team:
            return None
        team.status = '已结束'
        db.session.commit()
        return team

    @staticmethod
    def delete(team_id):
        """删除拼车"""
        team = Team.query.get(team_id)
        if not team:
            return False
        db.session.delete(team)
        db.session.commit()
        return True
