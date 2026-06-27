/**
 * 房间模块 API
 * 处理房间/场景管理相关功能
 */
import apiClient from './request'

// 获取房间列表
export const getRoomList = (params) => {
  return apiClient.get('/room/', { params })
}

// 获取房间详情
export const getRoomById = (id) => {
  return apiClient.get(`/room/${id}`)
}

// 创建房间
export const createRoom = (data) => {
  return apiClient.post('/room/', data)
}

// 更新房间
export const updateRoom = (id, data) => {
  return apiClient.put(`/room/${id}`, data)
}

// 删除房间
export const deleteRoom = (id) => {
  return apiClient.delete(`/room/${id}`)
}

// 获取房间类型
export const getRoomTypes = () => {
  return apiClient.get('/room/types')
}

// 设置房间状态（可用/维护中/已预约）
export const setRoomStatus = (id, status) => {
  return apiClient.post(`/room/${id}/status`, { status })
}

// 获取房间设备
export const getRoomDevices = (id) => {
  return apiClient.get(`/room/${id}/devices`)
}

// 更新房间设备
export const updateRoomDevices = (id, data) => {
  return apiClient.post(`/room/${id}/devices`, data)
}

// 获取房间主题
export const getRoomThemes = () => {
  return apiClient.get('/room/themes')
}

// 获取房间可预约时段
export const getRoomAvailableSlots = (id, params) => {
  return apiClient.get(`/room/${id}/slots`, { params })
}

// 房间批量操作
export const batchUpdateRooms = (data) => {
  return apiClient.post('/room/batch', data)
}
