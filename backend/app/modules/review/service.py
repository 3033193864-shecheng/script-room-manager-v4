"""
Review（评价）模块

提供顾客评价的业务逻辑层封装。
"""

from app.modules.review.repository import ReviewRepository
from app.common.exceptions import NotFoundError, ValidationError


class ReviewService:
    """评价服务层"""

    @staticmethod
    def get_all_reviews():
        """获取所有评价"""
        reviews = ReviewRepository.list_all()
        return [r.to_dict() for r in reviews]

    @staticmethod
    def get_review_by_id(review_id):
        """获取单个评价"""
        review = ReviewRepository.get_by_id(review_id)
        if not review:
            raise NotFoundError('评价不存在')
        return review.to_dict()

    @staticmethod
    def get_reviews_by_session(session_id):
        """获取场次的评价"""
        reviews = ReviewRepository.get_by_session(session_id)
        return [r.to_dict() for r in reviews]

    @staticmethod
    def create_review(session_id, reviewer_name, rating, content=None):
        """创建评价"""
        if not session_id:
            raise ValidationError('场次ID不能为空')
        if not reviewer_name or not reviewer_name.strip():
            raise ValidationError('评价人姓名不能为空')
        if rating < 1 or rating > 5:
            raise ValidationError('评分必须在1-5之间')
        
        review = ReviewRepository.create(
            session_id=session_id,
            reviewer_name=reviewer_name.strip(),
            rating=rating,
            content=content.strip() if content else None
        )
        return review.to_dict()

    @staticmethod
    def delete_review(review_id):
        """删除评价"""
        success = ReviewRepository.delete(review_id)
        if not success:
            raise NotFoundError('评价不存在')

    @staticmethod
    def get_avg_rating():
        """获取平均评分"""
        return ReviewRepository.get_avg_rating()
