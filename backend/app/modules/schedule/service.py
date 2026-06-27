"""
Schedule（排班）模块

提供DM排班的业务逻辑层封装。
"""

from app.modules.schedule.repository import ScheduleRepository
from app.common.exceptions import NotFoundError, ValidationError


class ScheduleService:
    """排班服务层"""

    @staticmethod
    def get_all_schedules():
        """获取所有排班"""
        schedules = ScheduleRepository.list_all()
        return [s.to_dict() for s in schedules]

    @staticmethod
    def get_schedule_by_id(schedule_id):
        """获取单个排班"""
        schedule = ScheduleRepository.get_by_id(schedule_id)
        if not schedule:
            raise NotFoundError('排班不存在')
        return schedule.to_dict()

    @staticmethod
    def get_schedules_by_date(work_date):
        """获取指定日期的排班"""
        schedules = ScheduleRepository.get_by_date(work_date)
        return [s.to_dict() for s in schedules]

    @staticmethod
    def get_schedules_by_host(host_id):
        """获取指定DM的排班"""
        schedules = ScheduleRepository.get_by_host(host_id)
        return [s.to_dict() for s in schedules]

    @staticmethod
    def create_schedule(host_id, room_id, work_date, shift='早班'):
        """创建排班"""
        if not host_id:
            raise ValidationError('DM ID不能为空')
        if not room_id:
            raise ValidationError('房间ID不能为空')
        if not work_date:
            raise ValidationError('排班日期不能为空')
        
        schedule = ScheduleRepository.create(
            host_id=host_id,
            room_id=room_id,
            work_date=work_date,
            shift=shift
        )
        return schedule.to_dict()

    @staticmethod
    def checkin(schedule_id):
        """签到"""
        schedule = ScheduleRepository.checkin(schedule_id)
        if not schedule:
            raise NotFoundError('排班不存在')
        return schedule.to_dict()

    @staticmethod
    def done(schedule_id):
        """完成"""
        schedule = ScheduleRepository.done(schedule_id)
        if not schedule:
            raise NotFoundError('排班不存在')
        return schedule.to_dict()

    @staticmethod
    def delete_schedule(schedule_id):
        """删除排班"""
        success = ScheduleRepository.delete(schedule_id)
        if not success:
            raise NotFoundError('排班不存在')
