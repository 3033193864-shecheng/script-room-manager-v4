/**
 * 统计模块 API
 * 处理营收统计、数据分析相关功能
 */
import apiClient from './request'

// 获取营收概览
export const getRevenueOverview = (params) => {
  return apiClient.get('/statistics/revenue/overview', { params })
}

// 获取营收趋势
export const getRevenueTrend = (params) => {
  return apiClient.get('/statistics/revenue/trend', { params })
}

// 获取营收明细
export const getRevenueDetail = (params) => {
  return apiClient.get('/statistics/revenue/detail', { params })
}

// 获取场次统计
export const getSessionStatistics = (params) => {
  return apiClient.get('/statistics/session', { params })
}

// 获取会员统计
export const getMemberStatistics = (params) => {
  return apiClient.get('/statistics/member', { params })
}

// 获取剧本热度排行
export const getScriptRanking = (params) => {
  return apiClient.get('/statistics/script/ranking', { params })
}

// 获取DM绩效统计
export const getDMPerformance = (params) => {
  return apiClient.get('/statistics/dm/performance', { params })
}

// 获取客流量统计
export const getCustomerFlow = (params) => {
  return apiClient.get('/statistics/customer/flow', { params })
}

// 获取转化率统计
export const getConversionRate = (params) => {
  return apiClient.get('/statistics/conversion', { params })
}

// 获取利润分析
export const getProfitAnalysis = (params) => {
  return apiClient.get('/statistics/profit', { params })
}

// 导出统计数据
export const exportStatistics = (params) => {
  return apiClient.get('/statistics/export', { params, responseType: 'blob' })
}

// 获取实时数据看板
export const getRealtimeDashboard = () => {
  return apiClient.get('/statistics/dashboard/realtime')
}

// 获取同比环比数据
export const getComparisonData = (params) => {
  return apiClient.get('/statistics/comparison', { params })
}
