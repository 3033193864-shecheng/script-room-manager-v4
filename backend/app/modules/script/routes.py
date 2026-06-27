"""剧本管理 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Script

script_bp = Blueprint('script', __name__, template_folder='../../templates/script')


@script_bp.route('/')
def index():
    """剧本列表"""
    scripts = Script.query.order_by(Script.created_at.desc()).all()
    return render_template('script/index.html', scripts=scripts)


@script_bp.route('/create', methods=['GET', 'POST'])
def create():
    """新增剧本"""
    if request.method == 'POST':
        script = Script(
            title=request.form.get('title', ''),
            script_type=request.form.get('script_type', ''),
            player_count=request.form.get('player_count', ''),
            difficulty=request.form.get('difficulty', ''),
            duration=request.form.get('duration', type=int),
            price=request.form.get('price', type=float, default=0),
        )
        db.session.add(script)
        db.session.commit()
        flash('剧本添加成功！')
        return redirect(url_for('script.index'))
    return render_template('script/create.html')


@script_bp.route('/<int:sid>/edit', methods=['GET', 'POST'])
def edit(sid):
    """编辑剧本"""
    script = Script.query.get_or_404(sid)
    if request.method == 'POST':
        script.title = request.form.get('title', script.title)
        script.script_type = request.form.get('script_type', script.script_type)
        script.player_count = request.form.get('player_count', script.player_count)
        script.difficulty = request.form.get('difficulty', script.difficulty)
        script.duration = request.form.get('duration', type=int) or script.duration
        script.price = request.form.get('price', type=float) or script.price
        db.session.commit()
        flash('修改成功')
        return redirect(url_for('script.index'))
    return render_template('script/edit.html', script=script)


@script_bp.route('/<int:sid>/delete', methods=['POST'])
def delete(sid):
    """删除剧本"""
    script = Script.query.get_or_404(sid)
    db.session.delete(script)
    db.session.commit()
    flash('已删除')
    return redirect(url_for('script.index'))
