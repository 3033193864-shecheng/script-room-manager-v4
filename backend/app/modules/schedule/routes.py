"""排班管理 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Schedule, Host, Room
from app.common.constants import *
from app.common.utils import str_to_date

schedule_bp = Blueprint('schedule', __name__, template_folder='../../templates/schedule')


@schedule_bp.route('/')
def index():
    """排班列表"""
    schedules = Schedule.query.order_by(Schedule.work_date.desc()).all()
    return render_template('schedule/index.html', schedules=schedules)


@schedule_bp.route('/create', methods=['GET', 'POST'])
def create():
    """新建排班"""
    if request.method == 'POST':
        host_id = request.form.get('host_id', type=int)
        room_id = request.form.get('room_id', type=int)
        work_date = request.form.get('work_date', '')
        shift = request.form.get('shift', '早班')

        schedule = Schedule(
            host_id=host_id,
            room_id=room_id,
            work_date=str_to_date(work_date) if work_date else None,
            shift=shift,
            status=SCHEDULE_STATUS_PLANNED,
        )
        db.session.add(schedule)
        db.session.commit()
        flash('排班成功！')
        return redirect(url_for('schedule.index'))

    hosts = Host.query.filter_by(status=HOST_STATUS_ACTIVE).all()
    rooms = Room.query.filter_by(status=ROOM_STATUS_AVAILABLE).all()
    return render_template('schedule/create.html', hosts=hosts, rooms=rooms)


@schedule_bp.route('/<int:sid>/checkin', methods=['POST'])
def checkin(sid):
    """签到"""
    schedule = Schedule.query.get_or_404(sid)
    schedule.status = SCHEDULE_STATUS_CHECKED
    db.session.commit()
    flash('签到成功')
    return redirect(url_for('schedule.index'))


@schedule_bp.route('/<int:sid>/done', methods=['POST'])
def done(sid):
    """完成"""
    schedule = Schedule.query.get_or_404(sid)
    schedule.status = SCHEDULE_STATUS_DONE
    db.session.commit()
    flash('已标记完成')
    return redirect(url_for('schedule.index'))


@schedule_bp.route('/<int:sid>/delete', methods=['POST'])
def delete(sid):
    """删除排班"""
    schedule = Schedule.query.get_or_404(sid)
    db.session.delete(schedule)
    db.session.commit()
    flash('已删除')
    return redirect(url_for('schedule.index'))
