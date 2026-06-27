"""场次运营 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Session, Script, Room, Host, Booking
from app.common.constants import *
from app.common.utils import str_to_datetime
from datetime import datetime

session_bp = Blueprint('session', __name__, template_folder='../../templates/session')


@session_bp.route('/')
def index():
    """场次列表"""
    sessions = Session.query.order_by(Session.created_at.desc()).all()
    return render_template('session/index.html', sessions=sessions)


@session_bp.route('/create', methods=['GET', 'POST'])
def create():
    """新建场次"""
    if request.method == 'POST':
        script_id = request.form.get('script_id', type=int)
        room_id = request.form.get('room_id', type=int)
        host_id = request.form.get('host_id', type=int)
        start_time_str = request.form.get('start_time', '')

        sess = Session(
            script_id=script_id,
            room_id=room_id,
            host_id=host_id,
            start_time=str_to_datetime(start_time_str) if start_time_str else None,
            status=SESSION_STATUS_PENDING,
        )
        db.session.add(sess)
        db.session.commit()
        flash('场次创建成功！')
        return redirect(url_for('session.index'))

    scripts = Script.query.all()
    rooms = Room.query.filter_by(status=ROOM_STATUS_AVAILABLE).all()
    hosts = Host.query.filter_by(status=HOST_STATUS_ACTIVE).all()
    return render_template('session/create.html', scripts=scripts, rooms=rooms, hosts=hosts)


@session_bp.route('/<int:sid>/start', methods=['POST'])
def start(sid):
    """开场（开始游戏）"""
    sess = Session.query.get_or_404(sid)
    sess.status = SESSION_STATUS_PLAYING
    sess.start_time = datetime.now()
    # 统计到场人数
    arrived = Booking.query.filter_by(session_id=sid, status=BOOKING_STATUS_ARRIVED).all()
    sess.player_count = sum(b.player_num for b in arrived)
    db.session.commit()
    flash('已开场！')
    return redirect(url_for('session.index'))


@session_bp.route('/<int:sid>/end', methods=['POST'])
def end(sid):
    """结束场次"""
    sess = Session.query.get_or_404(sid)
    sess.status = SESSION_STATUS_FINISHED
    sess.end_time = datetime.now()
    db.session.commit()
    flash('场次已结束')
    return redirect(url_for('session.index'))


@session_bp.route('/<int:sid>/checkin', methods=['GET', 'POST'])
def checkin(sid):
    """签到（场次维度）"""
    sess = Session.query.get_or_404(sid)
    if request.method == 'POST':
        booking_id = request.form.get('booking_id', type=int)
        booking = Booking.query.get_or_404(booking_id)
        booking.status = BOOKING_STATUS_ARRIVED
        db.session.commit()
        flash(f'{booking.player_name} 已签到')
        return redirect(url_for('session.checkin', sid=sid))

    bookings = Booking.query.filter_by(session_id=sid).all()
    return render_template('session/checkin.html', session=sess, bookings=bookings)
