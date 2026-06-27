/**
 * DM/主持人模块 API
 * 处理DM管理相关功能
 */
import apiClient from './request'

// 获取DM列表
export const getHostList = (params) => {
  return apiClient.get('/host/', { params })
}

// 获取DM详情
export const getHostById = (id) => {
  return apiClient.get(`/host/${id}`)
}

// 创建DM
export const createHost = (data) => {
  return apiClient.post('/host/', data)
}

// 更新DM
export const updateHost = (id, data) => {
  return apiClient.put(`/host/${id}`, data)
}

// 删除DM
export const deleteHost = (id) => {
  return apiClient.delete(`/host/${id}`)
}

// 获取DM技能/特长
export const getHostSkills = () => {
  return apiClient.get('/host/skills')
}

// 获取DM擅长类型
export const getHostGenres = () => {
  return apiClient.get('/host/genres')
}

// 设置DM状态（在职/休假/离职）
export const setHostStatus = (id, status) => {
  return apiClient.post(`/host/${id}/status`, { status })
}

// 获取DM档期
export const getHostSchedule = (id, params) => {
  return apiClient.get(`/host/${id}/schedule`, { params })
}

// 获取DM评价
export const getHostReviews = (id, params) => {
  return apiClient.get(`/host/${id}/reviews`)
}

// 获取DM绩效
export const getHostPerformance = (id, params) => {
  return apiClient.get(`/host/${id}/performance`, { params })
}

// DM考勤记录
export const getHostAttendance = (id, params) => {
  return apiClient.get(`/host/${id}/attendance`, { params })
}

// 批量设置DM状态
export const batchSetHostStatus = (data) => {
  return apiClient.post('/host/batch/status', data)
}
