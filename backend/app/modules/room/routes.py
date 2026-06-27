"""房间管理 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Room
from app.common.constants import *

room_bp = Blueprint('room', __name__, template_folder='../../templates/room')


@room_bp.route('/')
def index():
    """房间列表"""
    rooms = Room.query.order_by(Room.created_at.desc()).all()
    return render_template('room/index.html', rooms=rooms)


@room_bp.route('/create', methods=['GET', 'POST'])
def create():
    """新增房间"""
    if request.method == 'POST':
        room = Room(
            name=request.form.get('name', ''),
            room_type=request.form.get('room_type', '剧本杀'),
            capacity=request.form.get('capacity', type=int, default=6),
            status=ROOM_STATUS_AVAILABLE,
        )
        db.session.add(room)
        db.session.commit()
        flash('房间添加成功！')
        return redirect(url_for('room.index'))
    return render_template('room/create.html')


@room_bp.route('/<int:rid>/edit', methods=['GET', 'POST'])
def edit(rid):
    """编辑房间"""
    room = Room.query.get_or_404(rid)
    if request.method == 'POST':
        room.name = request.form.get('name', room.name)
        room.room_type = request.form.get('room_type', room.room_type)
        room.capacity = request.form.get('capacity', type=int) or room.capacity
        room.status = request.form.get('status', room.status)
        db.session.commit()
        flash('修改成功')
        return redirect(url_for('room.index'))
    return render_template('room/edit.html', room=room)


@room_bp.route('/<int:rid>/toggle', methods=['POST'])
def toggle(rid):
    """切换房间状态"""
    room = Room.query.get_or_404(rid)
    if room.status == ROOM_STATUS_AVAILABLE:
        room.status = ROOM_STATUS_MAINTENANCE
    else:
        room.status = ROOM_STATUS_AVAILABLE
    db.session.commit()
    flash(f'房间状态已切换为 {room.status}')
    return redirect(url_for('room.index'))
