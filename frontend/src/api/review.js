/**
 * 评价模块 API
 * 处理玩家评价相关功能
 */
import apiClient from './request'

// 获取评价列表
export const getReviewList = (params) => {
  return apiClient.get('/review/', { params })
}

// 获取评价详情
export const getReviewById = (id) => {
  return apiClient.get(`/review/${id}`)
}

// 创建评价
export const createReview = (data) => {
  return apiClient.post('/review/', data)
}

// 回复评价
export const replyReview = (id, data) => {
  return apiClient.post(`/review/${id}/reply`, data)
}

// 删除评价
export const deleteReview = (id) => {
  return apiClient.delete(`/review/${id}`)
}

// 获取剧本评分
export const getScriptRating = (scriptId) => {
  return apiClient.get(`/review/script/${scriptId}/rating`)
}

// 获取DM评分
export const getDMRating = (dmId) => {
  return apiClient.get(`/review/dm/${dmId}/rating`)
}

// 获取好评/差评列表
export const getReviewsByType = (type, params) => {
  return apiClient.get(`/review/type/${type}`, { params })
}

// 获取待回复评价
export const getPendingReviews = () => {
  return apiClient.get('/review/pending')
}

// 获取评价统计
export const getReviewStatistics = (params) => {
  return apiClient.get('/review/statistics', { params })
}
