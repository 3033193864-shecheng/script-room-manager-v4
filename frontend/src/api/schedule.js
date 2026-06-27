/**
 * 排班模块 API
 * 处理DM/主持人排班相关功能
 */
import apiClient from './request'

// 获取排班列表
export const getScheduleList = (params) => {
  return apiClient.get('/schedule/', { params })
}

// 获取排班详情
export const getScheduleById = (id) => {
  return apiClient.get(`/schedule/${id}`)
}

// 创建排班
export const createSchedule = (data) => {
  return apiClient.post('/schedule/', data)
}

// 更新排班
export const updateSchedule = (id, data) => {
  return apiClient.put(`/schedule/${id}`, data)
}

// 删除排班
export const deleteSchedule = (id) => {
  return apiClient.delete(`/schedule/${id}`)
}

// 获取DM可用时间段
export const getDMAvailableSlots = (dmId, params) => {
  return apiClient.get(`/schedule/dm/${dmId}/slots`, { params })
}

// 获取排班日历
export const getScheduleCalendar = (params) => {
  return apiClient.get('/schedule/calendar', { params })
}

// 批量创建排班
export const batchCreateSchedule = (data) => {
  return apiClient.post('/schedule/batch', data)
}

// 获取排班统计
export const getScheduleStatistics = (params) => {
  return apiClient.get('/schedule/statistics', { params })
}

// 获取某DM的排班
export const getDMSchedule = (dmId, params) => {
  return apiClient.get(`/schedule/dm/${dmId}`, { params })
}
