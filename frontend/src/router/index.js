import { createRouter, createWebHistory } from 'vue-router'

// 路由配置
const routes = [
  {
    path: '/',
    name: '首页仪表盘',
    component: () => import('@/views/dashboard/index.vue'),
    meta: { title: '首页仪表盘' }
  },
  {
    path: '/booking',
    name: '预约场次',
    component: () => import('@/views/booking/index.vue'),
    meta: { title: '预约场次' }
  },
  {
    path: '/carpool',
    name: '拼车组队',
    component: () => import('@/views/carpool/index.vue'),
    meta: { title: '拼车组队' }
  },
  {
    path: '/session',
    name: '场次运营',
    component: () => import('@/views/session/index.vue'),
    meta: { title: '场次运营' }
  },
  {
    path: '/schedule',
    name: '排班管理',
    component: () => import('@/views/schedule/index.vue'),
    meta: { title: '排班管理' }
  },
  {
    path: '/settlement',
    name: '离场结算',
    component: () => import('@/views/settlement/index.vue'),
    meta: { title: '离场结算' }
  },
  {
    path: '/review',
    name: '评价管理',
    component: () => import('@/views/review/index.vue'),
    meta: { title: '评价管理' }
  },
  {
    path: '/member',
    name: '会员积分',
    component: () => import('@/views/member/index.vue'),
    meta: { title: '会员积分' }
  },
  {
    path: '/statistics',
    name: '营收统计',
    component: () => import('@/views/statistics/index.vue'),
    meta: { title: '营收统计' }
  },
  {
    path: '/script',
    name: '剧本管理',
    component: () => import('@/views/script/index.vue'),
    meta: { title: '剧本管理' }
  },
  {
    path: '/room',
    name: '房间管理',
    component: () => import('@/views/room/index.vue'),
    meta: { title: '房间管理' }
  },
  {
    path: '/host',
    name: 'DM管理',
    component: () => import('@/views/host/index.vue'),
    meta: { title: 'DM管理' }
  },
  {
    path: '/inventory',
    name: '库存管理',
    component: () => import('@/views/inventory/index.vue'),
    meta: { title: '库存管理' }
  },
  // 登录页（如果需要）
  {
    path: '/login',
    name: '登录',
    component: () => import('@/views/login/index.vue'),
    meta: { title: '登录', hidden: true }
  },
  // 404 页面
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/not-found/index.vue'),
    meta: { title: '页面不存在', hidden: true }
  }
]

// 创建路由实例
const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫 - 权限验证（可根据需要启用）
router.beforeEach((to, from, next) => {
  // 设置页面标题
  if (to.meta.title) {
    document.title = `${to.meta.title} - 剧本杀&密室门店管理系统`
  }
  next()
})

export default router
