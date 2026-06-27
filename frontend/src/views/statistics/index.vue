<template>
  <div class="statistics-page">
    <div class="page-header">
      <h2>营收统计</h2>
      <div class="header-actions">
        <el-date-picker
          v-model="dateRange"
          type="daterange"
          range-separator="至"
          start-placeholder="开始日期"
          end-placeholder="结束日期"
          @change="handleDateChange"
        />
        <el-button type="primary" @click="refreshData">
          <el-icon><Refresh /></el-icon>
          刷新
        </el-button>
      </div>
    </div>

    <!-- 营收概览 -->
    <el-row :gutter="20" class="overview-cards">
      <el-col :span="6">
        <el-card class="overview-card">
          <div class="overview-content">
            <div class="overview-icon" style="background: #409eff;">
              <el-icon><Money /></el-icon>
            </div>
            <div class="overview-info">
              <p class="label">今日营收</p>
              <p class="value">¥{{ overviewData.todayRevenue }}</p>
              <p class="compare">较昨日 +12.5%</p>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="overview-card">
          <div class="overview-content">
            <div class="overview-icon" style="background: #67c23a;">
              <el-icon><DataLine /></el-icon>
            </div>
            <div class="overview-info">
              <p class="label">本月营收</p>
              <p class="value">¥{{ overviewData.monthRevenue }}</p>
              <p class="compare">较上月 +8.3%</p>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="overview-card">
          <div class="overview-content">
            <div class="overview-icon" style="background: #e6a23c;">
              <el-icon><User /></el-icon>
            </div>
            <div class="overview-info">
              <p class="label">今日客流</p>
              <p class="value">{{ overviewData.todayCustomers }}人</p>
              <p class="compare">较昨日 +5.2%</p>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="overview-card">
          <div class="overview-content">
            <div class="overview-icon" style="background: #f56c6c;">
              <el-icon><VideoPlay /></el-icon>
            </div>
            <div class="overview-info">
              <p class="label">今日场次</p>
              <p class="value">{{ overviewData.todaySessions }}场</p>
              <p class="compare">上座率 {{ overviewData.occupancyRate }}%</p>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 图表区域 -->
    <el-row :gutter="20" class="chart-rows">
      <el-col :span="16">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>营收趋势</span>
              <el-radio-group v-model="trendType" size="small">
                <el-radio-button label="day">按日</el-radio-button>
                <el-radio-button label="week">按周</el-radio-button>
                <el-radio-button label="month">按月</el-radio-button>
              </el-radio-group>
            </div>
          </template>
          <div ref="revenueChartRef" style="height: 350px;"></div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card>
          <template #header>
            <span>营收构成</span>
          </template>
          <div ref="compositionChartRef" style="height: 350px;"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="chart-rows">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>剧本热度排行</span>
          </template>
          <el-table :data="scriptRanking" stripe>
            <el-table-column type="index" label="排名" width="60" />
            <el-table-column prop="name" label="剧本名称" min-width="150" />
            <el-table-column prop="playCount" label="场次" width="80" />
            <el-table-column prop="peopleCount" label="人数" width="80" />
            <el-table-column prop="revenue" label="营收" width="100">
              <template #default="{ row }">¥{{ row.revenue }}</template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>DM绩效排行</span>
          </template>
          <el-table :data="dmRanking" stripe>
            <el-table-column type="index" label="排名" width="60" />
            <el-table-column prop="name" label="DM" width="100" />
            <el-table-column prop="sessionCount" label="场次" width="80" />
            <el-table-column prop="rating" label="评分" width="80">
              <template #default="{ row }">
                <el-rate v-model="row.rating" disabled size="small" />
              </template>
            </el-table-column>
            <el-table-column prop="revenue" label="创收" width="100">
              <template #default="{ row }">¥{{ row.revenue }}</template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, onUnmounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Refresh, Money, DataLine, User, VideoPlay } from '@element-plus/icons-vue'

const dateRange = ref([])
const trendType = ref('day')
const revenueChartRef = ref(null)
const compositionChartRef = ref(null)

const overviewData = reactive({
  todayRevenue: 5680,
  monthRevenue: 168500,
  todayCustomers: 86,
  todaySessions: 12,
  occupancyRate: 78
})

const scriptRanking = ref([
  { name: '《星际穿越》', playCount: 45, peopleCount: 320, revenue: 28160 },
  { name: '《古墓探险》', playCount: 38, peopleCount: 228, revenue: 22344 },
  { name: '《民国往事》', playCount: 32, peopleCount: 192, revenue: 14976 }
])

const dmRanking = ref([
  { name: '小明', sessionCount: 52, rating: 4.9, revenue: 45680 },
  { name: '小红', sessionCount: 48, rating: 4.8, revenue: 42360 },
  { name: '小刚', sessionCount: 45, rating: 4.7, revenue: 39690 }
])

let revenueChart = null
let compositionChart = null

const initCharts = () => {
  // 使用原生 echarts 或简单模拟
  // 实际项目中需要安装 echarts 并导入
  console.log('Charts initialized')
}

const refreshData = () => {
  ElMessage.success('数据已刷新')
}

const handleDateChange = () => {
  ElMessage.info('日期范围已更新')
}

onMounted(() => {
  initCharts()
})

onUnmounted(() => {
  // 清理图表实例
})
</script>

<style scoped>
.statistics-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.header-actions { display: flex; gap: 10px; }

.overview-cards { margin-bottom: 20px; }
.overview-card { cursor: pointer; }
.overview-content { display: flex; align-items: center; gap: 16px; }
.overview-icon { width: 56px; height: 56px; border-radius: 12px; display: flex; align-items: center; justify-content: center; color: #fff; font-size: 24px; }
.overview-info { flex: 1; }
.overview-info .label { color: #909399; font-size: 14px; margin: 0 0 4px 0; }
.overview-info .value { color: #303133; font-size: 24px; font-weight: bold; margin: 0 0 4px 0; }
.overview-info .compare { color: #67c23a; font-size: 12px; margin: 0; }

.chart-rows { margin-bottom: 20px; }
.card-header { display: flex; justify-content: space-between; align-items: center; }
</style>