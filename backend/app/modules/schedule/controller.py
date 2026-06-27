"""
Schedule（排班）模块

提供排班的控制层封装。
"""

from flask import request
from app.modules.schedule.service import ScheduleService
from app.common.utils import str_to_date


class ScheduleController:
    """排班控制器"""

    @staticmethod
    def get_all():
        """获取所有排班"""
        return ScheduleService.get_all_schedules()

    @staticmethod
    def get_one(schedule_id):
        """获取单个排班"""
        return ScheduleService.get_schedule_by_id(schedule_id)

    @staticmethod
    def get_by_date():
        """获取指定日期的排班"""
        date_str = request.args.get('date', '')
        if date_str:
            work_date = str_to_date(date_str)
            return ScheduleService.get_schedules_by_date(work_date)
        return []

    @staticmethod
    def get_by_host():
        """获取指定DM的排班"""
        host_id = request.args.get('host_id', type=int)
        if host_id:
            return ScheduleService.get_schedules_by_host(host_id)
        return []

    @staticmethod
    def create():
        """创建排班"""
        work_date_str = request.form.get('work_date', '')
        work_date = str_to_date(work_date_str) if work_date_str else None
        
        return ScheduleService.create_schedule(
            host_id=request.form.get('host_id', type=int),
            room_id=request.form.get('room_id', type=int),
            work_date=work_date,
            shift=request.form.get('shift', '早班')
        )

    @staticmethod
    def checkin(schedule_id):
        """签到"""
        return ScheduleService.checkin(schedule_id)

    @staticmethod
    def done(schedule_id):
        """完成"""
        return ScheduleService.done(schedule_id)

    @staticmethod
    def delete(schedule_id):
        """删除排班"""
        ScheduleService.delete_schedule(schedule_id)
