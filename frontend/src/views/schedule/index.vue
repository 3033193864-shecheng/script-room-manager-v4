<template>
  <div class="schedule-page">
    <div class="page-header">
      <h2>排班管理</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          新建排班
        </el-button>
        <el-button @click="refreshData">
          <el-icon><Refresh /></el-icon>
          刷新
        </el-button>
      </div>
    </div>

    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="DM">
          <el-select v-model="filterForm.hostId" placeholder="全部" clearable>
            <el-option label="小明" :value="1" />
            <el-option label="小红" :value="2" />
            <el-option label="小刚" :value="3" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期">
          <el-date-picker v-model="filterForm.date" type="date" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleFilter">查询</el-button>
          <el-button @click="resetFilter">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card>
      <el-table :data="tableData" stripe v-loading="loading">
        <el-table-column prop="id" label="编号" width="80" />
        <el-table-column prop="hostName" label="DM" width="100" />
        <el-table-column prop="date" label="日期" width="120" />
        <el-table-column label="班次" width="120">
          <template #default="{ row }">
            {{ row.shiftStart }} - {{ row.shiftEnd }}
          </template>
        </el-table-column>
        <el-table-column prop="scriptName" label="负责剧本" min-width="150" />
        <el-table-column prop="roomName" label="房间" width="100" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === '正常' ? 'success' : 'warning'">{{ row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="remark" label="备注" min-width="150" show-overflow-tooltip />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('edit', row)">编辑</el-button>
            <el-button type="danger" link @click="deleteSchedule(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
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
        <el-form-item label="开始时间" prop="shiftStart">
          <el-time-picker v-model="formData.shiftStart" style="width: 100%" />
        </el-form-item>
        <el-form-item label="结束时间" prop="shiftEnd">
          <el-time-picker v-model="formData.shiftEnd" style="width: 100%" />
        </el-form-item>
        <el-form-item label="负责剧本" prop="scriptId">
          <el-select v-model="formData.scriptId" style="width: 100%">
            <el-option label="《星际穿越》" :value="1" />
            <el-option label="《古墓探险》" :value="2" />
          </el-select>
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="formData.remark" type="textarea" rows="3" />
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

const filterForm = reactive({ hostId: '', date: '' })
const tableData = ref([])
const loading = ref(false)
const dialogVisible = ref(false)
const dialogTitle = ref('新建排班')
const formRef = ref(null)

const formData = reactive({
  id: null, hostId: null, date: '', shiftStart: '', shiftEnd: '', scriptId: null, remark: ''
})

const formRules = {
  hostId: [{ required: true, message: '请选择DM', trigger: 'change' }],
  date: [{ required: true, message: '请选择日期', trigger: 'change' }],
  shiftStart: [{ required: true, message: '请选择开始时间', trigger: 'change' }],
  shiftEnd: [{ required: true, message: '请选择结束时间', trigger: 'change' }]
}

const loadData = () => {
  tableData.value = [
    { id: 1, hostName: '小明', date: '2024-01-15', shiftStart: '09:00', shiftEnd: '18:00', scriptName: '《星际穿越》', roomName: '星际舱A', status: '正常', remark: '' },
    { id: 2, hostName: '小红', date: '2024-01-15', shiftStart: '14:00', shiftEnd: '22:00', scriptName: '《古墓探险》', roomName: '古墓厅', status: '正常', remark: '' },
    { id: 3, hostName: '小刚', date: '2024-01-15', shiftStart: '10:00', shiftEnd: '19:00', scriptName: '《民国往事》', roomName: '民国会馆', status: '请假', remark: '临时请假' }
  ]
}

const refreshData = () => { loadData(); ElMessage.success('刷新成功') }
const handleFilter = () => loadData()
const resetFilter = () => { filterForm.hostId = ''; filterForm.date = ''; loadData() }

const openDialog = (type, row = null) => {
  dialogTitle.value = type === 'create' ? '新建排班' : '编辑排班'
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

const deleteSchedule = (row) => {
  ElMessageBox.confirm('确定要删除该排班吗？', '提示', { type: 'warning' }).then(() => {
    ElMessage.success('删除成功')
    loadData()
  })
}

onMounted(() => loadData())
</script>

<style scoped>
.schedule-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.header-actions { display: flex; gap: 10px; }
.filter-card { margin-bottom: 20px; }
</style>
