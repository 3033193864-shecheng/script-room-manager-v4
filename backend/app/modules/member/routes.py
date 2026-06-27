"""会员积分 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Member, Point
from app.common.constants import *

member_bp = Blueprint('member', __name__, template_folder='../../templates/member')


@member_bp.route('/')
def index():
    """会员列表"""
    members = Member.query.order_by(Member.created_at.desc()).all()
    return render_template('member/index.html', members=members)


@member_bp.route('/create', methods=['GET', 'POST'])
def create():
    """新增会员"""
    if request.method == 'POST':
        name = request.form.get('name', '')
        phone = request.form.get('phone', '')
        gender = request.form.get('gender', '')
        level = request.form.get('level', '普通会员')

        member = Member(name=name, phone=phone, gender=gender, level=level)
        db.session.add(member)
        db.session.commit()
        flash('会员添加成功！')
        return redirect(url_for('member.index'))

    return render_template('member/create.html')


@member_bp.route('/<int:mid>')
def detail(mid):
    """会员详情 + 积分流水"""
    member = Member.query.get_or_404(mid)
    points = Point.query.filter_by(member_id=mid).order_by(Point.created_at.desc()).all()
    return render_template('member/detail.html', member=member, points=points)


@member_bp.route('/<int:mid>/recharge', methods=['POST'])
def recharge(mid):
    """充值"""
    member = Member.query.get_or_404(mid)
    amount = request.form.get('amount', type=float, default=0)
    member.balance += amount

    point_change = int(amount)
    member.total_points += point_change
    point_log = Point(
        member_id=mid,
        change_amount=point_change,
        reason=POINT_REASON_MANUAL,
        balance_after=member.total_points,
    )
    db.session.add(point_log)
    db.session.commit()
    flash(f'充值 ¥{amount}，获得积分 {point_change}')
    return redirect(url_for('member.detail', mid=mid))


@member_bp.route('/<int:mid>/adjust_points', methods=['POST'])
def adjust_points(mid):
    """手动调整积分"""
    member = Member.query.get_or_404(mid)
    change = request.form.get('change_amount', type=int, default=0)
    reason = request.form.get('reason', POINT_REASON_MANUAL)

    member.total_points += change
    point_log = Point(
        member_id=mid,
        change_amount=change,
        reason=reason,
        balance_after=member.total_points,
    )
    db.session.add(point_log)
    db.session.commit()
    flash(f'积分调整 {change:+d}，当前 {member.total_points}')
    return redirect(url_for('member.detail', mid=mid))
