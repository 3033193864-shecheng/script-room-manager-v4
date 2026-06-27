/**
 * 预约模块 API
 * 处理剧本杀/密室预约相关功能
 */
import apiClient from './request'

// 获取预约列表
export const getBookingList = (params) => {
  return apiClient.get('/booking/', { params })
}

// 获取预约详情
export const getBookingById = (id) => {
  return apiClient.get(`/booking/${id}`)
}

// 创建预约
export const createBooking = (data) => {
  return apiClient.post('/booking/', data)
}

// 更新预约
export const updateBooking = (id, data) => {
  return apiClient.put(`/booking/${id}`, data)
}

// 删除预约
export const deleteBooking = (id) => {
  return apiClient.delete(`/booking/${id}`)
}

// 取消预约
export const cancelBooking = (id) => {
  return apiClient.post(`/booking/${id}/cancel`)
}

// 确认预约
export const confirmBooking = (id) => {
  return apiClient.post(`/booking/${id}/confirm`)
}

// 获取可用时间段
export const getAvailableSlots = (params) => {
  return apiClient.get('/booking/slots', { params })
}

// 获取预约统计
export const getBookingStatistics = (params) => {
  return apiClient.get('/booking/statistics', { params })
}
