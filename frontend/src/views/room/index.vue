<template>
  <div class="room-page">
    <div class="page-header">
      <h2>房间管理</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          新建房间
        </el-button>
      </div>
    </div>

    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="房间类型">
          <el-select v-model="filterForm.type" placeholder="全部" clearable>
            <el-option label="剧本杀包间" value="script" />
            <el-option label="密室" value="escape" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filterForm.status" placeholder="全部" clearable>
            <el-option label="可用" value="available" />
            <el-option label="维护中" value="maintenance" />
            <el-option label="已预约" value="reserved" />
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
        <el-table-column prop="name" label="房间名称" min-width="120" />
        <el-table-column prop="type" label="类型" width="120">
          <template #default="{ row }">
            <el-tag :type="row.type === '剧本杀' ? 'primary' : 'success'">{{ row.type }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="capacity" label="容量" width="80">
          <template #default="{ row }">{{ row.capacity }}人</template>
        </el-table-column>
        <el-table-column prop="area" label="面积" width="80">
          <template #default="{ row }">{{ row.area }}㎡</template>
        </el-table-column>
        <el-table-column prop="floor" label="楼层" width="80" />
        <el-table-column prop="equipment" label="设备" min-width="150" show-overflow-tooltip />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ row.statusText }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('edit', row)">编辑</el-button>
            <el-button :type="row.status === 'available' ? 'warning' : 'success'" link @click="toggleRoomStatus(row)">
              {{ row.status === 'available' ? '维护' : '启用' }}
            </el-button>
            <el-button type="danger" link @click="deleteRoom(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
        <el-form-item label="房间名称" prop="name">
          <el-input v-model="formData.name" placeholder="请输入房间名称" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="类型" prop="type">
              <el-select v-model="formData.type" style="width: 100%">
                <el-option label="剧本杀包间" value="剧本杀" />
                <el-option label="密室" value="密室" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="楼层">
              <el-input-number v-model="formData.floor" :min="1" :max="10" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="容量">
              <el-input-number v-model="formData.capacity" :min="1" :max="20" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="面积(㎡)">
              <el-input-number v-model="formData.area" :min="1" :max="500" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="设备">
          <el-input v-model="formData.equipment" placeholder="请输入主要设备，多个用逗号分隔" />
        </el-form-item>
        <el-form-item label="简介">
          <el-input v-model="formData.description" type="textarea" rows="3" />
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
import { Plus } from '@element-plus/icons-vue'

const filterForm = reactive({ type: '', status: '' })
const tableData = ref([])
const dialogVisible = ref(false)
const dialogTitle = ref('新建房间')
const formRef = ref(null)

const formData = reactive({
  id: null, name: '', type: '剧本杀', floor: 1, capacity: 8, area: 50, equipment: '', description: ''
})

const formRules = {
  name: [{ required: true, message: '请输入房间名称', trigger: 'blur' }],
  type: [{ required: true, message: '请选择类型', trigger: 'change' }]
}

const getStatusType = (status) => {
  const map = { available: 'success', maintenance: 'warning', reserved: 'info' }
  return map[status] || 'info'
}

const loadData = () => {
  tableData.value = [
    { id: 1, name: '星际舱A', type: '剧本杀', capacity: 8, area: 50, floor: 1, equipment: '投影仪、音响、中央空调', status: 'available', statusText: '可用' },
    { id: 2, name: '古墓厅', type: '剧本杀', capacity: 6, area: 45, floor: 1, equipment: '投影仪、烟雾机、灯光系统', status: 'available', statusText: '可用' },
    { id: 3, name: '民国会馆', type: '剧本杀', capacity: 10, area: 60, floor: 2, equipment: '投影仪、老式家具、留声机', status: 'reserved', statusText: '已预约' },
    { id: 4, name: '神秘病房', type: '密室', capacity: 4, area: 30, floor: 2, equipment: '机关道具、电子密码锁、监控', status: 'maintenance', statusText: '维护中' }
  ]
}

const handleFilter = () => loadData()
const resetFilter = () => { filterForm.type = ''; filterForm.status = ''; loadData() }

const openDialog = (type, row = null) => {
  dialogTitle.value = type === 'create' ? '新建房间' : '编辑房间'
  if (row) Object.assign(formData, row)
  else Object.assign(formData, { id: null, name: '', type: '剧本杀', floor: 1, capacity: 8, area: 50, equipment: '', description: '' })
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

const toggleRoomStatus = (row) => {
  const newStatus = row.status === 'available' ? 'maintenance' : 'available'
  ElMessage.success(`房间已${newStatus === 'available' ? '启用' : '设为维护'}`)
  loadData()
}

const deleteRoom = (row) => {
  ElMessageBox.confirm('确定要删除该房间吗？', '提示', { type: 'warning' }).then(() => {
    ElMessage.success('删除成功')
    loadData()
  })
}

onMounted(() => loadData())
</script>

<style scoped>
.room-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.filter-card { margin-bottom: 20px; }
</style>
