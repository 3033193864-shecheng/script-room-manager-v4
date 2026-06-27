<template>
  <div class="dashboard">
    <!-- 欢迎信息 -->
    <div class="welcome-section">
      <h1>欢迎使用剧本杀&密室门店管理系统</h1>
      <p>您好，{{ userStore.userInfo.name }}！今天是 {{ currentDate }}</p>
    </div>

    <!-- 关键数据卡片 -->
    <el-row :gutter="20" class="stat-cards">
      <el-col :span="6">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-content">
            <div class="stat-icon" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
              <el-icon><Money /></el-icon>
            </div>
            <div class="stat-info">
              <p class="stat-label">今日营收</p>
              <p class="stat-value">¥{{ dashboardData.todayRevenue || 0 }}</p>
              <p class="stat-compare">较昨日 {{ revenueChange }}</p>
            </div>
          </div>
        </el-card>
      </el-col>

      <el-col :span="6">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-content">
            <div class="stat-icon" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
              <el-icon><VideoPlay /></el-icon>
            </div>
            <div class="stat-info">
              <p class="stat-label">今日场次</p>
              <p class="stat-value">{{ dashboardData.todaySessions || 0 }}</p>
              <p class="stat-compare">进行中 {{ dashboardData.activeSessions || 0 }}</p>
            </div>
          </div>
        </el-card>
      </el-col>

      <el-col :span="6">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-content">
            <div class="stat-icon" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
              <el-icon><Calendar /></el-icon>
            </div>
            <div class="stat-info">
              <p class="stat-label">预约数</p>
              <p class="stat-value">{{ dashboardData.bookings || 0 }}</p>
              <p class="stat-compare">待确认 {{ dashboardData.pendingBookings || 0 }}</p>
            </div>
          </div>
        </el-card>
      </el-col>

      <el-col :span="6">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-content">
            <div class="stat-icon" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-info">
              <p class="stat-label">会员数</p>
              <p class="stat-value">{{ dashboardData.members || 0 }}</p>
              <p class="stat-compare">活跃 {{ dashboardData.activeMembers || 0 }}</p>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 快捷操作和数据概览 -->
    <el-row :gutter="20" class="content-rows">
      <!-- 快捷操作 -->
      <el-col :span="8">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>快捷操作</span>
            </div>
          </template>
          <div class="quick-actions">
            <el-button type="primary" @click="$router.push('/booking')">
              <el-icon><Plus /></el-icon>
              新建预约
            </el-button>
            <el-button type="success" @click="$router.push('/session')">
              <el-icon><VideoPlay /></el-icon>
              开场
            </el-button>
            <el-button type="warning" @click="$router.push('/carpool')">
              <el-icon><User /></el-icon>
              拼车组队
            </el-button>
            <el-button type="info" @click="$router.push('/settlement')">
              <el-icon><Money /></el-icon>
              结算
            </el-button>
          </div>
        </el-card>
      </el-col>

      <!-- 今日待办 -->
      <el-col :span="8">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>今日待办</span>
              <el-badge :value="todos.length" :hidden="todos.length === 0" />
            </div>
          </template>
          <el-timeline>
            <el-timeline-item
              v-for="todo in todos"
              :key="todo.id"
              :type="todo.type"
              :hollow="todo.completed"
            >
              <p :class="{ completed: todo.completed }">{{ todo.content }}</p>
            </el-timeline-item>
          </el-timeline>
          <el-empty v-if="todos.length === 0" description="暂无待办事项" />
        </el-card>
      </el-col>

      <!-- 库存预警 -->
      <el-col :span="8">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>库存预警</span>
              <el-tag type="danger">{{ alerts.length }} 项</el-tag>
            </div>
          </template>
          <el-alert
            v-for="alert in alerts"
            :key="alert.id"
            :title="alert.title"
            :type="alert.type"
            :description="alert.description"
            show-icon
            :closable="false"
            style="margin-bottom: 8px;"
          />
          <el-empty v-if="alerts.length === 0" description="库存充足" />
        </el-card>
      </el-col>
    </el-row>

    <!-- 场次概览表格 -->
    <el-row :gutter="20" class="content-rows">
      <el-col :span="24">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>进行中的场次</span>
              <el-button type="primary" link @click="$router.push('/session')">
                查看更多
              </el-button>
            </div>
          </template>
          <el-table :data="activeSessions" stripe>
            <el-table-column prop="scriptName" label="剧本/密室" />
            <el-table-column prop="roomName" label="房间" />
            <el-table-column prop="hostName" label="DM" />
            <el-table-column prop="startTime" label="开始时间" />
            <el-table-column prop="participants" label="人数">
              <template #default="{ row }">
                {{ row.currentCount }}/{{ row.maxCount }}
              </template>
            </el-table-column>
            <el-table-column prop="status" label="状态">
              <template #default="{ row }">
                <el-tag :type="row.status === '进行中' ? 'success' : 'info'">
                  {{ row.status }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column label="操作" width="150">
              <template #default="{ row }">
                <el-button type="primary" link @click="viewSession(row)">查看</el-button>
                <el-button type="success" link @click="endSession(row)">结束</el-button>
              </template>
            </el-table-column>
          </el-table>
          <el-empty v-if="activeSessions.length === 0" description="暂无进行中的场次" />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store'
import { Money, VideoPlay, Calendar, User, Plus } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()

// 当前日期
const currentDate = computed(() => {
  const now = new Date()
  return `${now.getFullYear()}年${now.getMonth() + 1}月${now.getDate()}日 ${['周日', '周一', '周二', '周三', '周四', '周五', '周六'][now.getDay()]}`
})

// 模拟数据
const dashboardData = ref({
  todayRevenue: 5680,
  todaySessions: 12,
  activeSessions: 3,
  bookings: 45,
  pendingBookings: 8,
  members: 328,
  activeMembers: 156
})

const revenueChange = computed(() => {
  return '+12.5%'
})

// 今日待办
const todos = ref([
  { id: 1, content: '下午2点《星际穿越》场次', type: 'primary', completed: false },
  { id: 2, content: '核对库存道具数量', type: 'warning', completed: false },
  { id: 3, content: 'DM排班调整', type: 'info', completed: true }
])

// 库存预警
const alerts = ref([
  { id: 1, title: '线索卡A-001', description: '库存不足 2 份', type: 'warning' },
  { id: 2, title: '民国服装套装', description: '已损坏 1 件', type: 'danger' }
])

// 进行中的场次
const activeSessions = ref([
  {
    id: 1,
    scriptName: '《星际穿越》',
    roomName: '星际舱A',
    hostName: '小明',
    startTime: '14:00',
    currentCount: 6,
    maxCount: 8,
    status: '进行中'
  },
  {
    id: 2,
    scriptName: '《古墓探险》',
    roomName: '古墓厅',
    hostName: '小红',
    startTime: '13:30',
    currentCount: 4,
    maxCount: 6,
    status: '进行中'
  }
])

// 查看场次详情
const viewSession = (row) => {
  router.push(`/session?id=${row.id}`)
}

// 结束场次
const endSession = (row) => {
  ElMessage.success(`场次 "${row.scriptName}" 已结束`)
}

onMounted(() => {
  // 实际项目中可以在这里调用 API 获取数据
})
</script>

<style scoped>
.dashboard {
  padding: 0;
}

.welcome-section {
  margin-bottom: 24px;
}

.welcome-section h1 {
  font-size: 24px;
  color: #303133;
  margin-bottom: 8px;
}

.welcome-section p {
  color: #909399;
  font-size: 14px;
}

.stat-cards {
  margin-bottom: 20px;
}

.stat-card {
  cursor: pointer;
  transition: transform 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
}

.stat-content {
  display: flex;
  align-items: center;
  gap: 16px;
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-size: 28px;
}

.stat-info {
  flex: 1;
}

.stat-label {
  color: #909399;
  font-size: 14px;
  margin: 0 0 4px 0;
}

.stat-value {
  color: #303133;
  font-size: 28px;
  font-weight: bold;
  margin: 0 0 4px 0;
}

.stat-compare {
  color: #67c23a;
  font-size: 12px;
  margin: 0;
}

.content-rows {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.quick-actions {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

.quick-actions .el-button {
  width: 100%;
}

.completed {
  text-decoration: line-through;
  color: #909399;
}
</style>