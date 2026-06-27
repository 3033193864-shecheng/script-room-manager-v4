"""工具函数"""

from datetime import datetime


def str_to_date(date_str, fmt='%Y-%m-%d'):
    """字符串转日期"""
    return datetime.strptime(date_str, fmt).date()


def str_to_datetime(dt_str, fmt='%Y-%m-%d %H:%M'):
    """字符串转日期时间"""
    return datetime.strptime(dt_str, fmt)


def now_str(fmt='%Y-%m-%d %H:%M:%S'):
    """当前时间字符串"""
    return datetime.now().strftime(fmt)


def calc_points(amount, rate=1):
    """消费金额转积分（1元=1积分）"""
    return int(amount * rate)
