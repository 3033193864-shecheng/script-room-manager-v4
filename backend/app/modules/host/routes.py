"""DM管理 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Host
from app.common.constants import *

host_bp = Blueprint('host', __name__, template_folder='../../templates/host')


@host_bp.route('/')
def index():
    """DM列表"""
    hosts = Host.query.order_by(Host.created_at.desc()).all()
    return render_template('host/index.html', hosts=hosts)


@host_bp.route('/create', methods=['GET', 'POST'])
def create():
    """新增DM"""
    if request.method == 'POST':
        host = Host(
            name=request.form.get('name', ''),
            phone=request.form.get('phone', ''),
            skill_tags=request.form.get('skill_tags', ''),
            status=HOST_STATUS_ACTIVE,
        )
        db.session.add(host)
        db.session.commit()
        flash('DM添加成功！')
        return redirect(url_for('host.index'))
    return render_template('host/create.html')


@host_bp.route('/<int:hid>/edit', methods=['GET', 'POST'])
def edit(hid):
    """编辑DM"""
    host = Host.query.get_or_404(hid)
    if request.method == 'POST':
        host.name = request.form.get('name', host.name)
        host.phone = request.form.get('phone', host.phone)
        host.skill_tags = request.form.get('skill_tags', host.skill_tags)
        host.status = request.form.get('status', host.status)
        db.session.commit()
        flash('修改成功')
        return redirect(url_for('host.index'))
    return render_template('host/edit.html', host=host)


@host_bp.route('/<int:hid>/toggle', methods=['POST'])
def toggle(hid):
    """切换DM状态"""
    host = Host.query.get_or_404(hid)
    if host.status == HOST_STATUS_ACTIVE:
        host.status = HOST_STATUS_REST
    elif host.status == HOST_STATUS_REST:
        host.status = HOST_STATUS_ACTIVE
    else:
        host.status = HOST_STATUS_ACTIVE
    db.session.commit()
    flash(f'DM状态已切换为 {host.status}')
    return redirect(url_for('host.index'))
