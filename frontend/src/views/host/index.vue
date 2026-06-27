<template>
  <div class="host-page">
    <div class="page-header">
      <h2>DM管理</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          新建DM
        </el-button>
      </div>
    </div>

    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="状态">
          <el-select v-model="filterForm.status" placeholder="全部" clearable>
            <el-option label="在职" value="working" />
            <el-option label="休假" value="vacation" />
            <el-option label="离职" value="left" />
          </el-select>
        </el-form-item>
        <el-form-item label="擅长类型">
          <el-select v-model="filterForm.genre" placeholder="全部" clearable>
            <el-option label="推理" value="推理" />
            <el-option label="恐怖" value="恐怖" />
            <el-option label="情感" value="情感" />
            <el-option label="欢乐" value="欢乐" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleFilter">查询</el-button>
          <el-button @click="resetFilter">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card>
      <el-table :data="tableData" stripe>
        <el-table-column prop="id" label="编号" width="80" />
        <el-table-column label="头像" width="80">
          <template #default="{ row }">
            <el-avatar :size="40">{{ row.name.charAt(0) }}</el-avatar>
          </template>
        </el-table-column>
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="phone" label="手机号" width="130" />
        <el-table-column prop="genres" label="擅长类型" min-width="150">
          <template #default="{ row }">
            <el-tag v-for="g in row.genres" :key="g" size="small" style="margin-right: 4px;">{{ g }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="rating" label="评分" width="120">
          <template #default="{ row }">
            <el-rate v-model="row.rating" disabled show-score />
          </template>
        </el-table-column>
        <el-table-column prop="sessionCount" label="场次" width="80" />
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ row.statusText }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('view', row)">详情</el-button>
            <el-button type="success" link @click="openDialog('edit', row)">编辑</el-button>
            <el-button :type="row.status === 'working' ? 'warning' : 'success'" link @click="toggleStatus(row)">
              {{ row.status === 'working' ? '休假' : '在职' }}
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
        <el-form-item label="姓名" prop="name">
          <el-input v-model="formData.name" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="手机号" prop="phone">
              <el-input v-model="formData.phone" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态" prop="status">
              <el-select v-model="formData.status" style="width: 100%">
                <el-option label="在职" value="working" />
                <el-option label="休假" value="vacation" />
                <el-option label="离职" value="left" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="擅长类型">
          <el-checkbox-group v-model="formData.genres">
            <el-checkbox label="推理" />
            <el-checkbox label="恐怖" />
            <el-checkbox label="情感" />
            <el-checkbox label="欢乐" />
            <el-checkbox label="科幻" />
          </el-checkbox-group>
        </el-form-item>
        <el-form-item label="简介">
          <el-input v-model="formData.bio" type="textarea" rows="3" />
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
import { ElMessage } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'

const filterForm = reactive({ status: '', genre: '' })
const tableData = ref([])
const dialogVisible = ref(false)
const dialogTitle = ref('新建DM')
const formRef = ref(null)

const formData = reactive({
  id: null, name: '', phone: '', status: 'working', genres: [], bio: ''
})

const formRules = {
  name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入手机号', trigger: 'blur' }]
}

const getStatusType = (status) => {
  const map = { working: 'success', vacation: 'warning', left: 'info' }
  return map[status] || 'info'
}

const loadData = () => {
  tableData.value = [
    { id: 1, name: '小明', phone: '13800138001', genres: ['推理', '恐怖'], rating: 4.9, sessionCount: 156, status: 'working', statusText: '在职' },
    { id: 2, name: '小红', phone: '13800138002', genres: ['情感', '欢乐'], rating: 4.8, sessionCount: 132, status: 'working', statusText: '在职' },
    { id: 3, name: '小刚', phone: '13800138003', genres: ['推理', '科幻'], rating: 4.7, sessionCount: 98, status: 'vacation', statusText: '休假' },
    { id: 4, name: '小丽', phone: '13800138004', genres: ['恐怖', '欢乐'], rating: 4.6, sessionCount: 87, status: 'working', statusText: '在职' }
  ]
}

const handleFilter = () => loadData()
const resetFilter = () => { filterForm.status = ''; filterForm.genre = ''; loadData() }

const openDialog = (type, row = null) => {
  dialogTitle.value = type === 'create' ? '新建DM' : type === 'edit' ? '编辑DM' : 'DM详情'
  if (row) Object.assign(formData, row)
  else Object.assign(formData, { id: null, name: '', phone: '', status: 'working', genres: [], bio: '' })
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

const toggleStatus = (row) => {
  const newStatus = row.status === 'working' ? 'vacation' : 'working'
  ElMessage.success(`已将${row.name}状态更新为${newStatus === 'working' ? '在职' : '休假'}`)
  loadData()
}

onMounted(() => loadData())
</script>

<style scoped>
.host-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.filter-card { margin-bottom: 20px; }
</style>
