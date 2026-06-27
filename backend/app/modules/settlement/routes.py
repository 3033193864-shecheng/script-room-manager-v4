"""离场结算 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Settlement, Session, Member, Point
from app.common.constants import *
from app.common.utils import calc_points

settlement_bp = Blueprint('settlement', __name__, template_folder='../../templates/settlement')


@settlement_bp.route('/')
def index():
    """结算列表"""
    settlements = Settlement.query.order_by(Settlement.created_at.desc()).all()
    return render_template('settlement/index.html', settlements=settlements)


@settlement_bp.route('/create/<int:session_id>', methods=['GET', 'POST'])
def create(session_id):
    """新建结算"""
    sess = Session.query.get_or_404(session_id)

    if request.method == 'POST':
        total_amount = request.form.get('total_amount', type=float, default=0)
        discount = request.form.get('discount', type=float, default=0)
        pay_method = request.form.get('pay_method', '现金')
        note = request.form.get('note', '')
        member_id = request.form.get('member_id', type=int) or None

        actual_amount = total_amount - discount
        points_earned = calc_points(actual_amount)

        settlement = Settlement(
            session_id=session_id,
            total_amount=total_amount,
            discount=discount,
            actual_amount=actual_amount,
            pay_method=pay_method,
            points_earned=points_earned,
            note=note,
        )
        db.session.add(settlement)

        # 如果是会员，累加积分
        if member_id:
            member = Member.query.get(member_id)
            if member:
                member.total_points += points_earned
                member.balance -= actual_amount if pay_method == '会员余额' else 0
                point_log = Point(
                    member_id=member_id,
                    change_amount=points_earned,
                    reason=POINT_REASON_CONSUME,
                    balance_after=member.total_points,
                )
                db.session.add(point_log)

        db.session.commit()
        flash(f'结算成功！实付 ¥{actual_amount}，获得积分 {points_earned}')
        return redirect(url_for('settlement.index'))

    members = Member.query.all()
    return render_template('settlement/create.html', session=sess, members=members)


@settlement_bp.route('/<int:sid>')
def detail(sid):
    """结算详情"""
    settlement = Settlement.query.get_or_404(sid)
    return render_template('settlement/detail.html', settlement=settlement)
