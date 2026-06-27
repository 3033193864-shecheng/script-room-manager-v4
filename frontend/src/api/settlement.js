/**
 * 结算模块 API
 * 处理离场结算相关功能
 */
import apiClient from './request'

// 获取结算列表
export const getSettlementList = (params) => {
  return apiClient.get('/settlement/', { params })
}

// 获取结算详情
export const getSettlementById = (id) => {
  return apiClient.get(`/settlement/${id}`)
}

// 创建结算
export const createSettlement = (data) => {
  return apiClient.post('/settlement/', data)
}

// 更新结算
export const updateSettlement = (id, data) => {
  return apiClient.put(`/settlement/${id}`, data)
}

// 删除结算
export const deleteSettlement = (id) => {
  return apiClient.delete(`/settlement/${id}`)
}

// 完成结算
export const completeSettlement = (id) => {
  return apiClient.post(`/settlement/${id}/complete`)
}

// 取消结算
export const cancelSettlement = (id) => {
  return apiClient.post(`/settlement/${id}/cancel`)
}

// 获取待结算
export const getPendingSettlements = () => {
  return apiClient.get('/settlement/pending')
}

// 打印结算单
export const printSettlement = (id) => {
  return apiClient.get(`/settlement/${id}/print`)
}

// 退款
export const refundSettlement = (id, data) => {
  return apiClient.post(`/settlement/${id}/refund`, data)
}

// 获取结算统计
export const getSettlementStatistics = (params) => {
  return apiClient.get('/settlement/statistics', { params })
}
