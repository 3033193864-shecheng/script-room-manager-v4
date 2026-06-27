"""
Review（评价）模块

提供数据校验和序列化功能。
"""


def validate_review_create(data):
    """校验创建评价参数"""
    errors = []
    
    if not data.get('session_id'):
        errors.append('场次ID不能为空')
    if not data.get('reviewer_name'):
        errors.append('评价人姓名不能为空')
    
    rating = data.get('rating', 5)
    try:
        rating = int(rating)
        if rating < 1 or rating > 5:
            errors.append('评分必须在1-5之间')
    except (ValueError, TypeError):
        errors.append('评分必须是整数')
    
    if errors:
        return False, '; '.join(errors)
    
    cleaned = {
        'session_id': data.get('session_id'),
        'reviewer_name': data.get('reviewer_name', '').strip(),
        'rating': rating,
        'content': data.get('content', '').strip() or None,
    }
    return True, cleaned


def to_review_dict(review):
    """序列化评价对象为字典"""
    if isinstance(review, dict):
        return review
    if hasattr(review, 'to_dict'):
        return review.to_dict()
    return dict(review)
