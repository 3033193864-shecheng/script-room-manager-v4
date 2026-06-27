"""
Review（评价）模块

提供评价的控制层封装。
"""

from flask import request
from app.modules.review.service import ReviewService


class ReviewController:
    """评价控制器"""

    @staticmethod
    def get_all():
        """获取所有评价"""
        return ReviewService.get_all_reviews()

    @staticmethod
    def get_one(review_id):
        """获取单个评价"""
        return ReviewService.get_review_by_id(review_id)

    @staticmethod
    def get_by_session(session_id):
        """获取场次评价"""
        return ReviewService.get_reviews_by_session(session_id)

    @staticmethod
    def create(session_id):
        """创建评价"""
        return ReviewService.create_review(
            session_id=session_id,
            reviewer_name=request.form.get('reviewer_name', '').strip(),
            rating=request.form.get('rating', type=int, default=5),
            content=request.form.get('content', '').strip()
        )

    @staticmethod
    def delete(review_id):
        """删除评价"""
        ReviewService.delete_review(review_id)

    @staticmethod
    def get_avg_rating():
        """获取平均评分"""
        return ReviewService.get_avg_rating()
