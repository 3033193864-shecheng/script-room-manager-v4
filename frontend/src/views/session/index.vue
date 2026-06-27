<template>
  <div class="session-page">
    <div class="page-header">
      <h2>场次运营</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          创建场次
        </el-button>
        <el-button @click="refreshData">
          <el-icon><Refresh /></el-icon>
          刷新
        </el-button>
      </div>
    </div>

    <!-- 筛选 -->
    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="日期">
          <el-date-picker v-model="filterForm.date" type="date" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filterForm.status" clearable>
            <el-option label="待开始" value="pending" />
            <el-option label="进行中" value="active" />
            <el-option label="已结束" value="ended" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleFilter">查询</el-button>
          <el-button @click="resetFilter">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 表格 -->
    <el-card>
      <el-table :data="tableData" stripe v-loading="loading">
        <el-table-column prop="id" label="编号" width="80" />
        <el-table-column prop="scriptName" label="剧本/密室" min-width="150" />
        <el-table-column prop="roomName" label="房间" width="100" />
        <el-table-column prop="hostName" label="DM" width="80" />
        <el-table-column prop="date" label="日期" width="120" />
        <el-table-column prop="time" label="时间" width="100" />
        <el-table-column label="人数" width="100">
          <template #default="{ row }">
            {{ row.currentCount }}/{{ row.maxCount }}
          </template>
        </el-table-column>
        <el-table-column prop="price" label="单价" width="80">
          <template #default="{ row }">
            ¥{{ row.price }}
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ row.statusText }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('view', row)">详情</el-button>
            <el-button
              v-if="row.status === 'pending'"
              type="success"
              link
              @click="startSession(row)"
            >
              开场
            </el-button>
            <el-button
              v-if="row.status === 'active'"
              type="warning"
              link
              @click="endSession(row)"
            >
              结束
            </el-button>
            <el-button type="danger" link @click="deleteSession(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 弹窗 -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
        <el-form-item label="剧本/密室" prop="scriptId">
          <el-select v-model="formData.scriptId" style="width: 100%">
            <el-option label="《星际穿越》" :value="1" />
            <el-option label="《古墓探险》" :value="2" />
            <el-option label="《民国往事》" :value="3" />
          </el-select>
        </el-form-item>
        <el-form-item label="房间" prop="roomId">
          <el-select v-model="formData.roomId" style="width: 100%">
            <el-option label="星际舱A" :value="1" />
            <el-option label="古墓厅" :value="2" />
            <el-option label="民国会馆" :value="3" />
          </el-select>
        </el-form-item>
        <el-form-item label="DM" prop="hostId">
          <el-select v-model="formData.hostId" style="width: 100%">
            <el-option label="小明" :value="1" />
            <el-option label="小红" :value="2" />
            <el-option label="小刚" :value="3" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期" prop="date">
          <el-date-picker v-model="formData.date" type="date" style="width: 100%" />
        </el-form-item>
        <el-form-item label="时间" prop="time">
          <el-time-picker v-model="formData.time" style="width: 100%" />
        </el-form-item>
        <el-form-item label="人数上限" prop="maxCount">
          <el-input-number v-model="formData.maxCount" :min="1" :max="20" />
        </el-form-item>
        <el-form-item label="单价" prop="price">
          <el-input-number v-model="formData.price" :min="0" :precision="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus, Refresh } from '@element-plus/icons-vue'

const filterForm = reactive({ date: '', status: '' })
const tableData = ref([])
const loading = ref(false)
const dialogVisible = ref(false)
const dialogTitle = ref('创建场次')
const dialogType = ref('create')
const formRef = ref(null)

const formData = reactive({
  id: null,
  scriptId: null,
  roomId: null,
  hostId: null,
  date: '',
  time: '',
  maxCount: 6,
  price: 98
})

const formRules = {
  scriptId: [{ required: true, message: '请选择剧本', trigger: 'change' }],
  roomId: [{ required: true, message: '请选择房间', trigger: 'change' }],
  hostId: [{ required: true, message: '请选择DM', trigger: 'change' }]
}

const getStatusType = (status) => {
  const map = { pending: 'warning', active: 'success', ended: 'info' }
  return map[status] || 'info'
}

const loadData = () => {
  tableData.value = [
    { id: 1, scriptName: '《星际穿越》', roomName: '星际舱A', hostName: '小明', date: '2024-01-15', time: '14:00', currentCount: 6, maxCount: 8, price: 88, status: 'active', statusText: '进行中' },
    { id: 2, scriptName: '《古墓探险》', roomName: '古墓厅', hostName: '小红', date: '2024-01-15', time: '15:00', currentCount: 4, maxCount: 6, price: 98, status: 'pending', statusText: '待开始' },
    { id: 3, scriptName: '《民国往事》', roomName: '民国会馆', hostName: '小刚', date: '2024-01-14', time: '14:00', currentCount: 6, maxCount: 6, price: 78, status: 'ended', statusText: '已结束' }
  ]
}

const refreshData = () => {
  loadData()
  ElMessage.success('刷新成功')
}

const handleFilter = () => loadData()
const resetFilter = () => { filterForm.date = ''; filterForm.status = ''; loadData() }

const openDialog = (type, row = null) => {
  dialogType.value = type
  dialogTitle.value = type === 'create' ? '创建场次' : '场次详情'
  if (row) Object.assign(formData, row)
  dialogVisible.value = true
}

const handleSubmit = async () => {
  if (!formRef.value) return
  await formRef.value.validate(() => {
    ElMessage.success('保存成功')
    dialogVisible.value = false
    loadData()
  })
}

const startSession = (row) => {
  ElMessageBox.confirm('确定要开场吗？', '提示').then(() => {
    ElMessage.success('场次已开始')
    loadData()
  })
}

const endSession = (row) => {
  ElMessageBox.confirm('确定要结束场次吗？', '提示').then(() => {
    ElMessage.success('场次已结束')
    loadData()
  })
}

const deleteSession = (row) => {
  ElMessageBox.confirm('确定要删除该场次吗？', '提示', { type: 'warning' }).then(() => {
    ElMessage.success('删除成功')
    loadData()
  })
}

onMounted(() => loadData())
</script>

<style scoped>
.session-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.header-actions { display: flex; gap: 10px; }
.filter-card { margin-bottom: 20px; }
</style>
