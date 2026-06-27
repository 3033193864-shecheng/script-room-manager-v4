/**
 * 拼车模块 API
 * 处理玩家拼车组队相关功能
 */
import apiClient from './request'

// 获取拼车列表
export const getCarpoolList = (params) => {
  return apiClient.get('/carpool/', { params })
}

// 获取拼车详情
export const getCarpoolById = (id) => {
  return apiClient.get(`/carpool/${id}`)
}

// 创建拼车
export const createCarpool = (data) => {
  return apiClient.post('/carpool/', data)
}

// 更新拼车
export const updateCarpool = (id, data) => {
  return apiClient.put(`/carpool/${id}`, data)
}

// 删除拼车
export const deleteCarpool = (id) => {
  return apiClient.delete(`/carpool/${id}`)
}

// 加入拼车
export const joinCarpool = (id, data) => {
  return apiClient.post(`/carpool/${id}/join`, data)
}

// 退出拼车
export const leaveCarpool = (id) => {
  return apiClient.post(`/carpool/${id}/leave`)
}

// 取消拼车
export const cancelCarpool = (id) => {
  return apiClient.post(`/carpool/${id}/cancel`)
}

// 获取可拼车的场次
export const getAvailableCarpools = (params) => {
  return apiClient.get('/carpool/available', { params })
}

// 获取我的拼车
export const getMyCarpools = () => {
  return apiClient.get('/carpool/my')
}
