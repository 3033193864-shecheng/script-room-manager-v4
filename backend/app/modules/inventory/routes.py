"""库存管理 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Inventory, Script

inventory_bp = Blueprint('inventory', __name__, template_folder='../../templates/inventory')


@inventory_bp.route('/')
def index():
    """库存列表"""
    items = Inventory.query.order_by(Inventory.created_at.desc()).all()
    return render_template('inventory/index.html', items=items)


@inventory_bp.route('/create', methods=['GET', 'POST'])
def create():
    """新增库存项"""
    if request.method == 'POST':
        item = Inventory(
            script_id=request.form.get('script_id', type=int),
            item_name=request.form.get('item_name', ''),
            quantity=request.form.get('quantity', type=int, default=1),
            status='正常',
        )
        db.session.add(item)
        db.session.commit()
        flash('库存项添加成功！')
        return redirect(url_for('inventory.index'))

    scripts = Script.query.all()
    return render_template('inventory/create.html', scripts=scripts)


@inventory_bp.route('/<int:iid>/edit', methods=['GET', 'POST'])
def edit(iid):
    """编辑库存"""
    item = Inventory.query.get_or_404(iid)
    if request.method == 'POST':
        item.item_name = request.form.get('item_name', item.item_name)
        item.quantity = request.form.get('quantity', type=int) or item.quantity
        item.status = request.form.get('status', item.status)
        db.session.commit()
        flash('修改成功')
        return redirect(url_for('inventory.index'))
    return render_template('inventory/edit.html', item=item)


@inventory_bp.route('/<int:iid>/delete', methods=['POST'])
def delete(iid):
    """删除库存项"""
    item = Inventory.query.get_or_404(iid)
    db.session.delete(item)
    db.session.commit()
    flash('已删除')
    return redirect(url_for('inventory.index'))
