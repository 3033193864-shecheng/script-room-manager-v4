/**
 * 会员模块 API
 * 处理会员管理、积分相关功能
 */
import apiClient from './request'

// 获取会员列表
export const getMemberList = (params) => {
  return apiClient.get('/member/', { params })
}

// 获取会员详情
export const getMemberById = (id) => {
  return apiClient.get(`/member/${id}`)
}

// 创建会员
export const createMember = (data) => {
  return apiClient.post('/member/', data)
}

// 更新会员
export const updateMember = (id, data) => {
  return apiClient.put(`/member/${id}`, data)
}

// 删除会员
export const deleteMember = (id) => {
  return apiClient.delete(`/member/${id}`)
}

// 会员充值
export const rechargeMember = (id, data) => {
  return apiClient.post(`/member/${id}/recharge`, data)
}

// 会员积分变动
export const changePoints = (id, data) => {
  return apiClient.post(`/member/${id}/points`, data)
}

// 获取会员积分记录
export const getPointsHistory = (id, params) => {
  return apiClient.get(`/member/${id}/points/history`, { params })
}

// 获取会员等级列表
export const getMemberLevels = () => {
  return apiClient.get('/member/levels')
}

// 会员升级
export const upgradeMember = (id, levelId) => {
  return apiClient.post(`/member/${id}/upgrade`, { levelId })
}

// 会员冻结/解冻
export const toggleMemberStatus = (id) => {
  return apiClient.post(`/member/${id}/toggle`)
}

// 搜索会员
export const searchMember = (keyword) => {
  return apiClient.get('/member/search', { params: { keyword } })
}

// 获取会员统计
export const getMemberStatistics = (params) => {
  return apiClient.get('/member/statistics', { params })
}
