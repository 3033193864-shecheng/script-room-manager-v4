import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { ElMessage } from 'element-plus'

export const useUserStore = defineStore('user', () => {
  // 用户信息
  const userInfo = ref({
    id: 1,
    name: '管理员',
    username: 'admin',
    avatar: '',
    role: 'admin',
    phone: '13800138000'
  })

  // 登录状态
  const isLoggedIn = ref(true)

  // 用户Token
  const token = ref(localStorage.getItem('token') || '')

  // 是否为管理员
  const isAdmin = computed(() => userInfo.value.role === 'admin')

  // 设置用户信息
  const setUserInfo = (info) => {
    userInfo.value = { ...userInfo.value, ...info }
  }

  // 设置Token
  const setToken = (newToken) => {
    token.value = newToken
    if (newToken) {
      localStorage.setItem('token', newToken)
    } else {
      localStorage.removeItem('token')
    }
  }

  // 登录
  const login = async (username, password) => {
    try {
      // 模拟登录
      const mockUser = {
        id: 1,
        name: '管理员',
        username: username,
        avatar: '',
        role: 'admin',
        phone: '13800138000'
      }
      const mockToken = 'mock_token_' + Date.now()
      
      setUserInfo(mockUser)
      setToken(mockToken)
      isLoggedIn.value = true
      
      ElMessage.success('登录成功')
      return true
    } catch (error) {
      ElMessage.error('登录失败')
      return false
    }
  }

  // 退出登录
  const logout = () => {
    userInfo.value = {}
    token.value = ''
    isLoggedIn.value = false
    localStorage.removeItem('token')
  }

  return {
    userInfo,
    isLoggedIn,
    token,
    isAdmin,
    setUserInfo,
    setToken,
    login,
    logout
  }
})

// 应用状态 store
export const useAppStore = defineStore('app', () => {
  // 侧边栏折叠状态
  const sidebarCollapsed = ref(false)

  // 加载状态
  const loading = ref(false)

  // 主题配置
  const theme = ref({
    primaryColor: '#409eff'
  })

  // 切换侧边栏
  const toggleSidebar = () => {
    sidebarCollapsed.value = !sidebarCollapsed.value
  }

  // 设置加载状态
  const setLoading = (state) => {
    loading.value = state
  }

  return {
    sidebarCollapsed,
    loading,
    theme,
    toggleSidebar,
    setLoading
  }
})
