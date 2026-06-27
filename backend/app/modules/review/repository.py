"""
Review（评价）模块

提供顾客评价的数据访问层封装。
"""

from app.models import Review
from app.extensions import db


class ReviewRepository:
    """评价数据访问层"""

    @staticmethod
    def list_all():
        """获取所有评价"""
        return Review.query.order_by(Review.created_at.desc()).all()

    @staticmethod
    def get_by_id(review_id):
        """根据ID获取评价"""
        return Review.query.get(review_id)

    @staticmethod
    def get_by_session(session_id):
        """根据场次获取评价"""
        return Review.query.filter_by(session_id=session_id).order_by(Review.created_at.desc()).all()

    @staticmethod
    def get_by_rating(rating):
        """根据评分获取评价"""
        return Review.query.filter_by(rating=rating).order_by(Review.created_at.desc()).all()

    @staticmethod
    def create(session_id, reviewer_name, rating, content=None):
        """创建评价"""
        review = Review(
            session_id=session_id,
            reviewer_name=reviewer_name,
            rating=rating,
            content=content
        )
        db.session.add(review)
        db.session.commit()
        return review

    @staticmethod
    def delete(review_id):
        """删除评价"""
        review = Review.query.get(review_id)
        if not review:
            return False
        db.session.delete(review)
        db.session.commit()
        return True

    @staticmethod
    def get_avg_rating():
        """获取平均评分"""
        from sqlalchemy import func
        result = db.session.query(func.avg(Review.rating)).scalar()
        return round(result, 1) if result else 0
