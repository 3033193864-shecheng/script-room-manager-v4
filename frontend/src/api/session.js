/**
 * 场次模块 API
 * 处理剧本杀/密室场次运营相关功能
 */
import apiClient from './request'

// 获取场次列表
export const getSessionList = (params) => {
  return apiClient.get('/session/', { params })
}

// 获取场次详情
export const getSessionById = (id) => {
  return apiClient.get(`/session/${id}`)
}

// 创建场次
export const createSession = (data) => {
  return apiClient.post('/session/', data)
}

// 更新场次
export const updateSession = (id, data) => {
  return apiClient.put(`/session/${id}`, data)
}

// 删除场次
export const deleteSession = (id) => {
  return apiClient.delete(`/session/${id}`)
}

// 开场
export const startSession = (id) => {
  return apiClient.post(`/session/${id}/start`)
}

// 结束场次
export const endSession = (id) => {
  return apiClient.post(`/session/${id}/end`)
}

// 获取进行中的场次
export const getActiveSessions = () => {
  return apiClient.get('/session/active')
}

// 获取场次参与者
export const getSessionParticipants = (id) => {
  return apiClient.get(`/session/${id}/participants`)
}

// 添加参与者
export const addParticipant = (sessionId, userId) => {
  return apiClient.post(`/session/${sessionId}/participant`, { userId })
}

// 移除参与者
export const removeParticipant = (sessionId, userId) => {
  return apiClient.delete(`/session/${sessionId}/participant/${userId}`)
}

// 获取场次模板
export const getSessionTemplates = () => {
  return apiClient.get('/session/templates')
}
