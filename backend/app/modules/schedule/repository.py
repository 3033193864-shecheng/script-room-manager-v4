"""
Schedule（排班）模块

提供DM排班的数据访问层封装。
"""

from app.models import Schedule
from app.extensions import db


class ScheduleRepository:
    """排班数据访问层"""

    @staticmethod
    def list_all():
        """获取所有排班"""
        return Schedule.query.order_by(Schedule.work_date.desc()).all()

    @staticmethod
    def get_by_id(schedule_id):
        """根据ID获取排班"""
        return Schedule.query.get(schedule_id)

    @staticmethod
    def get_by_host(host_id):
        """根据DM获取排班"""
        return Schedule.query.filter_by(host_id=host_id).order_by(Schedule.work_date.desc()).all()

    @staticmethod
    def get_by_date(work_date):
        """根据日期获取排班"""
        return Schedule.query.filter_by(work_date=work_date).all()

    @staticmethod
    def get_by_status(status):
        """根据状态获取排班"""
        return Schedule.query.filter_by(status=status).order_by(Schedule.work_date.desc()).all()

    @staticmethod
    def create(host_id, room_id, work_date, shift='早班', status='已排班'):
        """创建排班"""
        schedule = Schedule(
            host_id=host_id,
            room_id=room_id,
            work_date=work_date,
            shift=shift,
            status=status
        )
        db.session.add(schedule)
        db.session.commit()
        return schedule

    @staticmethod
    def update(schedule_id, **kwargs):
        """更新排班"""
        schedule = Schedule.query.get(schedule_id)
        if not schedule:
            return None
        for key, value in kwargs.items():
            if hasattr(schedule, key):
                setattr(schedule, key, value)
        db.session.commit()
        return schedule

    @staticmethod
    def checkin(schedule_id):
        """签到"""
        schedule = Schedule.query.get(schedule_id)
        if not schedule:
            return None
        schedule.status = '已签到'
        db.session.commit()
        return schedule

    @staticmethod
    def done(schedule_id):
        """完成"""
        schedule = Schedule.query.get(schedule_id)
        if not schedule:
            return None
        schedule.status = '已完成'
        db.session.commit()
        return schedule

    @staticmethod
    def delete(schedule_id):
        """删除排班"""
        schedule = Schedule.query.get(schedule_id)
        if not schedule:
            return False
        db.session.delete(schedule)
        db.session.commit()
        return True
