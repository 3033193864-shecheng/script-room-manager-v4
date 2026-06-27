"""统一响应封装"""

from flask import jsonify


def success(data=None, message='操作成功'):
    """成功响应"""
    return jsonify({'code': 0, 'message': message, 'data': data})


def fail(message='操作失败', code=-1):
    """失败响应"""
    return jsonify({'code': code, 'message': message, 'data': None})


def paginate(query, page, per_page=10):
    """分页查询"""
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return {
        'items': [item.to_dict() if hasattr(item, 'to_dict') else str(item)
                  for item in pagination.items],
        'total': pagination.total,
        'page': page,
        'per_page': per_page,
    }
