"""评价 - 路由层"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Review, Session

review_bp = Blueprint('review', __name__, template_folder='../../templates/review')


@review_bp.route('/')
def index():
    """评价列表"""
    reviews = Review.query.order_by(Review.created_at.desc()).all()
    return render_template('review/index.html', reviews=reviews)


@review_bp.route('/create/<int:session_id>', methods=['GET', 'POST'])
def create(session_id):
    """新建评价"""
    Session.query.get_or_404(session_id)

    if request.method == 'POST':
        reviewer_name = request.form.get('reviewer_name', '')
        rating = request.form.get('rating', type=int, default=5)
        content = request.form.get('content', '')

        review = Review(
            session_id=session_id,
            reviewer_name=reviewer_name,
            rating=rating,
            content=content,
        )
        db.session.add(review)
        db.session.commit()
        flash('评价提交成功！')
        return redirect(url_for('review.index'))

    return render_template('review/create.html', session_id=session_id)


@review_bp.route('/<int:rid>/delete', methods=['POST'])
def delete(rid):
    """删除评价"""
    review = Review.query.get_or_404(rid)
    db.session.delete(review)
    db.session.commit()
    flash('已删除')
    return redirect(url_for('review.index'))
