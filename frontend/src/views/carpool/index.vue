<template>
  <div class="carpool-page">
    <div class="page-header">
      <h2>拼车组队</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          发起拼车
        </el-button>
      </div>
    </div>

    <!-- 筛选 -->
    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="剧本类型">
          <el-select v-model="filterForm.scriptType" placeholder="全部" clearable>
            <el-option label="剧本杀" value="script" />
            <el-option label="密室逃脱" value="room" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期">
          <el-date-picker v-model="filterForm.date" type="date" placeholder="选择日期" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleFilter">查询</el-button>
          <el-button @click="resetFilter">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 拼车列表 -->
    <el-row :gutter="20">
      <el-col v-for="item in carpoolList" :key="item.id" :span="8">
        <el-card class="carpool-card" shadow="hover">
          <template #header>
            <div class="card-header">
              <span class="script-name">{{ item.scriptName }}</span>
              <el-tag :type="item.status === '招募中' ? 'success' : 'info'">
                {{ item.status }}
              </el-tag>
            </div>
          </template>
          
          <div class="card-body">
            <div class="info-row">
              <el-icon><User /></el-icon>
              <span>发起人：{{ item.creatorName }}</span>
            </div>
            <div class="info-row">
              <el-icon><Calendar /></el-icon>
              <span>{{ item.date }} {{ item.time }}</span>
            </div>
            <div class="info-row">
              <el-icon><Location /></el-icon>
              <span>{{ item.roomName }}</span>
            </div>
            <div class="info-row">
              <el-icon><User /></el-icon>
              <span>人数：{{ item.currentCount }}/{{ item.maxCount }}</span>
            </div>
            
            <!-- 进度条 -->
            <el-progress
              :percentage="Math.round((item.currentCount / item.maxCount) * 100)"
              :status="item.currentCount >= item.maxCount ? 'success' : ''"
              style="margin: 16px 0;"
            />
            
            <!-- 参与者列表 -->
            <div class="participants">
              <el-avatar
                v-for="p in item.participants.slice(0, 5)"
                :key="p.id"
                :size="32"
                :src="p.avatar"
                style="margin-right: 4px;"
              >
                {{ p.name?.charAt(0) }}
              </el-avatar>
              <span v-if="item.participants.length > 5" class="more">
                +{{ item.participants.length - 5 }}
              </span>
            </div>
          </div>
          
          <template #footer>
            <div class="card-footer">
              <span class="price">¥{{ item.price }}/人</span>
              <el-button
                v-if="item.status === '招募中' && item.currentCount < item.maxCount"
                type="primary"
                size="small"
                @click="joinCarpool(item)"
              >
                加入拼车
              </el-button>
              <el-button v-else size="small" disabled>
                {{ item.currentCount >= item.maxCount ? '已满员' : '已结束' }}
              </el-button>
            </div>
          </template>
        </el-card>
      </el-col>
    </el-row>

    <!-- 空状态 -->
    <el-empty v-if="carpoolList.length === 0" description="暂无拼车信息" />

    <!-- 新建拼车弹窗 -->
    <el-dialog v-model="dialogVisible" title="发起拼车" width="500px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
        <el-form-item label="剧本/密室" prop="scriptId">
          <el-select v-model="formData.scriptId" placeholder="请选择" style="width: 100%">
            <el-option label="《星际穿越》" :value="1" />
            <el-option label="《古墓探险》" :value="2" />
          </el-select>
        </el-form-item>
        <el-form-item label="房间" prop="roomId">
          <el-select v-model="formData.roomId" placeholder="请选择" style="width: 100%">
            <el-option label="星际舱A" :value="1" />
            <el-option label="古墓厅" :value="2" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期" prop="date">
          <el-date-picker v-model="formData.date" type="date" style="width: 100%" />
        </el-form-item>
        <el-form-item label="时间" prop="time">
          <el-time-picker v-model="formData.time" style="width: 100%" />
        </el-form-item>
        <el-form-item label="人数上限" prop="maxCount">
          <el-input-number v-model="formData.maxCount" :min="2" :max="20" />
        </el-form-item>
        <el-form-item label="人均价格" prop="price">
          <el-input-number v-model="formData.price" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="formData.remark" type="textarea" rows="3" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定发起</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Plus, User, Calendar, Location } from '@element-plus/icons-vue'

const filterForm = reactive({
  scriptType: '',
  date: ''
})

const carpoolList = ref([])
const dialogVisible = ref(false)
const formRef = ref(null)

const formData = reactive({
  scriptId: null,
  roomId: null,
  date: '',
  time: '',
  maxCount: 6,
  price: 98,
  remark: ''
})

const formRules = {
  scriptId: [{ required: true, message: '请选择剧本', trigger: 'change' }],
  date: [{ required: true, message: '请选择日期', trigger: 'change' }],
  time: [{ required: true, message: '请选择时间', trigger: 'change' }]
}

const loadData = () => {
  carpoolList.value = [
    {
      id: 1,
      scriptName: '《星际穿越》',
      creatorName: '小明',
      date: '2024-01-15',
      time: '14:00',
      roomName: '星际舱A',
      currentCount: 4,
      maxCount: 8,
      price: 88,
      status: '招募中',
      participants: [
        { id: 1, name: '小明', avatar: '' },
        { id: 2, name: '小红', avatar: '' },
        { id: 3, name: '小刚', avatar: '' },
        { id: 4, name: '小丽', avatar: '' }
      ]
    },
    {
      id: 2,
      scriptName: '《古墓探险》',
      creatorName: '阿杰',
      date: '2024-01-15',
      time: '16:00',
      roomName: '古墓厅',
      currentCount: 6,
      maxCount: 6,
      price: 98,
      status: '已满员',
      participants: [
        { id: 1, name: '阿杰', avatar: '' },
        { id: 2, name: '小美', avatar: '' }
      ]
    }
  ]
}

const handleFilter = () => {
  loadData()
}

const resetFilter = () => {
  filterForm.scriptType = ''
  filterForm.date = ''
  loadData()
}

const openDialog = (type) => {
  dialogVisible.value = true
}

const joinCarpool = (item) => {
  ElMessage.success(`已加入 ${item.scriptName} 的拼车`)
  loadData()
}

const handleSubmit = async () => {
  if (!formRef.value) return
  await formRef.value.validate(() => {
    ElMessage.success('拼车发起成功')
    dialogVisible.value = false
    loadData()
  })
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.carpool-page {
  padding: 0;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.page-header h2 {
  margin: 0;
}

.filter-card {
  margin-bottom: 20px;
}

.carpool-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.script-name {
  font-weight: bold;
  font-size: 16px;
}

.card-body {
  min-height: 180px;
}

.info-row {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
  color: #606266;
}

.info-row .el-icon {
  color: #409eff;
}

.participants {
  display: flex;
  align-items: center;
  margin-top: 8px;
}

.more {
  margin-left: 8px;
  color: #909399;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.price {
  font-size: 20px;
  color: #f56c6c;
  font-weight: bold;
}
</style>