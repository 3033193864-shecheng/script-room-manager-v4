/**
 * 剧本模块 API
 * 处理剧本管理相关功能
 */
import apiClient from './request'

// 获取剧本列表
export const getScriptList = (params) => {
  return apiClient.get('/script/', { params })
}

// 获取剧本详情
export const getScriptById = (id) => {
  return apiClient.get(`/script/${id}`)
}

// 创建剧本
export const createScript = (data) => {
  return apiClient.post('/script/', data)
}

// 更新剧本
export const updateScript = (id, data) => {
  return apiClient.put(`/script/${id}`, data)
}

// 删除剧本
export const deleteScript = (id) => {
  return apiClient.delete(`/script/${id}`)
}

// 获取剧本分类
export const getScriptCategories = () => {
  return apiClient.get('/script/categories')
}

// 获取剧本标签
export const getScriptTags = () => {
  return apiClient.get('/script/tags')
}

// 获取剧本难度等级
export const getDifficultyLevels = () => {
  return apiClient.get('/script/difficulty')
}

// 设置剧本状态（上线/下线）
export const setScriptStatus = (id, status) => {
  return apiClient.post(`/script/${id}/status`, { status })
}

// 获取剧本库存
export const getScriptStock = (id) => {
  return apiClient.get(`/script/${id}/stock`)
}

// 更新剧本库存
export const updateScriptStock = (id, stock) => {
  return apiClient.post(`/script/${id}/stock`, { stock })
}

// 获取剧本推荐
export const getRecommendedScripts = (params) => {
  return apiClient.get('/script/recommended', { params })
}

// 剧本复制
export const duplicateScript = (id) => {
  return apiClient.post(`/script/${id}/duplicate`)
}
