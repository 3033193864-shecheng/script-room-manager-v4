"""预约模型"""

from app.extensions import db
from app.models.base import BaseMixin


class Booking(BaseMixin, db.Model):
    """预约记录"""
    __tablename__ = 'booking'

    session_id = db.Column(db.Integer, db.ForeignKey('session.id'), comment='场次ID')
    player_id = db.Column(db.Integer, db.ForeignKey('player.id'), comment='玩家ID')
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), comment='会员ID(可选)')
    team_id = db.Column(db.Integer, db.ForeignKey('team.id'), comment='队伍ID(拼车)')
    player_name = db.Column(db.String(50), comment='预约人姓名')
    phone = db.Column(db.String(20), comment='联系电话')
    player_num = db.Column(db.Integer, default=1, comment='预约人数')
    status = db.Column(db.String(20), default='已预约', comment='状态:已预约/已到场/已取消')

    def __repr__(self):
        return f'<Booking {self.id} {self.player_name}>'

    def to_dict(self):
        """
        转换为字典格式，便于 JSON 序列化
        
        外键字段返回关联对象的名称
        
        Returns:
            dict: 预约信息字典
        """
        # 获取关联对象的信息
        session_info = None
        player_name_info = None
        member_name = None
        team_leader = None
        
        if self.session:
            session_info = {
                'id': self.session.id,
                'status': self.session.status,
                'script_title': self.session.script.title if self.session.script else None,
            }
        if self.player:
            player_name_info = self.player.nickname
        if self.member:
            member_name = self.member.name
        if self.team:
            team_leader = self.team.leader_name
        
        return {
            'id': self.id,
            'session_id': self.session_id,
            'session_info': session_info,  # 返回场次简要信息
            'player_id': self.player_id,
            'player_nickname': player_name_info or self.player_name,  # 优先返回昵称
            'member_id': self.member_id,
            'member_name': member_name,
            'team_id': self.team_id,
            'team_leader': team_leader,
            'player_name': self.player_name,
            'phone': self.phone,
            'player_num': self.player_num,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None,
            'updated_at': self.updated_at.strftime('%Y-%m-%d %H:%M:%S') if self.updated_at else None,
        }
