"""拼车组队 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Team, Booking, Session
from app.common.constants import *

carpool_bp = Blueprint('carpool', __name__, template_folder='../../templates/carpool')


@carpool_bp.route('/')
def index():
    """拼车列表"""
    teams = Team.query.filter(Team.status != TEAM_STATUS_CLOSED).order_by(Team.created_at.desc()).all()
    return render_template('carpool/index.html', teams=teams)


@carpool_bp.route('/create', methods=['GET', 'POST'])
def create():
    """发起拼车"""
    if request.method == 'POST':
        session_id = request.form.get('session_id', type=int)
        leader_name = request.form.get('leader_name', '')
        target_num = request.form.get('target_num', type=int, default=6)

        team = Team(
            session_id=session_id,
            leader_name=leader_name,
            target_num=target_num,
            current_num=1,
            status=TEAM_STATUS_RECRUITING,
        )
        db.session.add(team)
        db.session.commit()
        flash('拼车发起成功！')
        return redirect(url_for('carpool.index'))

    sessions = Session.query.filter_by(status=SESSION_STATUS_PENDING).all()
    return render_template('carpool/create.html', sessions=sessions)


@carpool_bp.route('/<int:tid>/join', methods=['GET', 'POST'])
def join(tid):
    """加入拼车"""
    team = Team.query.get_or_404(tid)
    if request.method == 'POST':
        player_name = request.form.get('player_name', '')
        phone = request.form.get('phone', '')
        join_num = request.form.get('join_num', type=int, default=1)

        from app.models import Player
        player = Player.query.filter_by(phone=phone).first()
        if not player:
            player = Player(nickname=player_name, phone=phone)
            db.session.add(player)
            db.session.flush()

        booking = Booking(
            session_id=team.session_id,
            player_id=player.id,
            team_id=team.id,
            player_name=player_name,
            phone=phone,
            player_num=join_num,
            status=BOOKING_STATUS_BOOKED,
        )
        db.session.add(booking)

        team.current_num += join_num
        if team.current_num >= team.target_num:
            team.status = TEAM_STATUS_FULL
        db.session.commit()
        flash('加入成功！')
        return redirect(url_for('carpool.index'))

    return render_template('carpool/join.html', team=team)


@carpool_bp.route('/<int:tid>/close', methods=['POST'])
def close(tid):
    """结束拼车"""
    team = Team.query.get_or_404(tid)
    team.status = TEAM_STATUS_CLOSED
    db.session.commit()
    flash('拼车已结束')
    return redirect(url_for('carpool.index'))
