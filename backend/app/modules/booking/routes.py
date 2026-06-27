"""预约场次 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Booking, Session, Player, Member, Team
from app.common.constants import *

booking_bp = Blueprint('booking', __name__, template_folder='../../templates/booking')


@booking_bp.route('/')
def index():
    """预约列表"""
    bookings = Booking.query.order_by(Booking.created_at.desc()).all()
    return render_template('booking/index.html', bookings=bookings)


@booking_bp.route('/create', methods=['GET', 'POST'])
def create():
    """新建预约"""
    if request.method == 'POST':
        session_id = request.form.get('session_id', type=int)
        player_name = request.form.get('player_name', '')
        phone = request.form.get('phone', '')
        player_num = request.form.get('player_num', type=int, default=1)
        member_id = request.form.get('member_id', type=int) or None

        # 查找或创建玩家
        player = Player.query.filter_by(phone=phone).first()
        if not player:
            player = Player(nickname=player_name, phone=phone)
            db.session.add(player)
            db.session.flush()

        booking = Booking(
            session_id=session_id,
            player_id=player.id,
            member_id=member_id,
            player_name=player_name,
            phone=phone,
            player_num=player_num,
            status=BOOKING_STATUS_BOOKED,
        )
        db.session.add(booking)
        db.session.commit()
        flash('预约成功！')
        return redirect(url_for('booking.index'))

    sessions = Session.query.filter_by(status=SESSION_STATUS_PENDING).all()
    members = Member.query.all()
    return render_template('booking/create.html', sessions=sessions, members=members)


@booking_bp.route('/<int:bid>/cancel', methods=['POST'])
def cancel(bid):
    """取消预约"""
    booking = Booking.query.get_or_404(bid)
    booking.status = BOOKING_STATUS_CANCELLED
    db.session.commit()
    flash('已取消预约')
    return redirect(url_for('booking.index'))


@booking_bp.route('/<int:bid>/arrive', methods=['POST'])
def arrive(bid):
    """签到到场"""
    booking = Booking.query.get_or_404(bid)
    booking.status = BOOKING_STATUS_ARRIVED
    db.session.commit()
    flash('已签到')
    return redirect(url_for('booking.index'))
