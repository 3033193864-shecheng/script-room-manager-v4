/**
 * 认证模块 API
 * 处理用户登录、登出、权限验证等
 */
import apiClient from './request'

// 用户登录
export const login = (data) => {
  return apiClient.post('/auth/login', data)
}

// 用户登出
export const logout = () => {
  return apiClient.post('/auth/logout')
}

// 获取当前用户信息
export const getCurrentUser = () => {
  return apiClient.get('/auth/current')
}

// 用户注册
export const register = (data) => {
  return apiClient.post('/auth/register', data)
}

// 修改密码
export const changePassword = (data) => {
  return apiClient.put('/auth/password', data)
}

// 刷新 Token
export const refreshToken = () => {
  return apiClient.post('/auth/refresh')
}
