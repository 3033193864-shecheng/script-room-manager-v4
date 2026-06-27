/**
 * 库存模块 API
 * 处理道具、服装、线索卡等库存管理相关功能
 */
import apiClient from './request'

// 获取库存列表
export const getInventoryList = (params) => {
  return apiClient.get('/inventory/', { params })
}

// 获取库存详情
export const getInventoryById = (id) => {
  return apiClient.get(`/inventory/${id}`)
}

// 创建库存
export const createInventory = (data) => {
  return apiClient.post('/inventory/', data)
}

// 更新库存
export const updateInventory = (id, data) => {
  return apiClient.put(`/inventory/${id}`, data)
}

// 删除库存
export const deleteInventory = (id) => {
  return apiClient.delete(`/inventory/${id}`)
}

// 获取库存分类
export const getInventoryCategories = () => {
  return apiClient.get('/inventory/categories')
}

// 获取库存类型
export const getInventoryTypes = () => {
  return apiClient.get('/inventory/types')
}

// 库存入库
export const stockIn = (id, data) => {
  return apiClient.post(`/inventory/${id}/in`, data)
}

// 库存出库
export const stockOut = (id, data) => {
  return apiClient.post(`/inventory/${id}/out`, data)
}

// 获取库存记录
export const getInventoryLogs = (id, params) => {
  return apiClient.get(`/inventory/${id}/logs`, { params })
}

// 库存盘点
export const inventoryCheck = (data) => {
  return apiClient.post('/inventory/check', data)
}

// 获取库存预警
export const getInventoryAlerts = () => {
  return apiClient.get('/inventory/alerts')
}

// 批量入库
export const batchStockIn = (data) => {
  return apiClient.post('/inventory/batch/in', data)
}

// 批量出库
export const batchStockOut = (data) => {
  return apiClient.post('/inventory/batch/out', data)
}

// 库存位置管理
export const getInventoryLocations = () => {
  return apiClient.get('/inventory/locations')
}

// 设置库存预警规则
export const setInventoryAlert = (id, alertRule) => {
  return apiClient.post(`/inventory/${id}/alert`, alertRule)
}
