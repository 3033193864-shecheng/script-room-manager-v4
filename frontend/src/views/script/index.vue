<template>
  <div class="script-page">
    <div class="page-header">
      <h2>剧本管理</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          新建剧本
        </el-button>
      </div>
    </div>

    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="剧本类型">
          <el-select v-model="filterForm.type" placeholder="全部" clearable>
            <el-option label="剧本杀" value="script" />
            <el-option label="密室逃脱" value="room" />
          </el-select>
        </el-form-item>
        <el-form-item label="剧本分类">
          <el-select v-model="filterForm.category" placeholder="全部" clearable>
            <el-option label="推理" value="推理" />
            <el-option label="恐怖" value="恐怖" />
            <el-option label="情感" value="情感" />
            <el-option label="欢乐" value="欢乐" />
            <el-option label="科幻" value="科幻" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filterForm.status" placeholder="全部" clearable>
            <el-option label="上架" value="online" />
            <el-option label="下架" value="offline" />
          </el-select>
        </el-form-item>
        <el-form-item label="搜索">
          <el-input v-model="filterForm.keyword" placeholder="剧本名称" clearable />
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
        <el-table-column prop="name" label="剧本名称" min-width="150" />
        <el-table-column prop="type" label="类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.type === '剧本杀' ? 'primary' : 'success'">{{ row.type }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="category" label="分类" width="80" />
        <el-table-column prop="difficulty" label="难度" width="80">
          <template #default="{ row }">
            <el-rate v-model="row.difficulty" disabled size="small" />
          </template>
        </el-table-column>
        <el-table-column prop="minPlayers" label="最少人数" width="80" />
        <el-table-column prop="maxPlayers" label="最多人数" width="80" />
        <el-table-column prop="duration" label="时长" width="80">
          <template #default="{ row }">{{ row.duration }}h</template>
        </el-table-column>
        <el-table-column prop="price" label="价格" width="80">
          <template #default="{ row }">¥{{ row.price }}</template>
        </el-table-column>
        <el-table-column prop="stock" label="库存" width="80" />
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-switch
              v-model="row.status"
              active-value="online"
              inactive-value="offline"
              @change="toggleStatus(row)"
            />
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('edit', row)">编辑</el-button>
            <el-button type="success" link @click="duplicate(row)">复制</el-button>
            <el-button type="danger" link @click="deleteScript(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
        <el-form-item label="剧本名称" prop="name">
          <el-input v-model="formData.name" placeholder="请输入剧本名称" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="类型" prop="type">
              <el-select v-model="formData.type" style="width: 100%">
                <el-option label="剧本杀" value="剧本杀" />
                <el-option label="密室逃脱" value="密室逃脱" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="分类" prop="category">
              <el-select v-model="formData.category" style="width: 100%">
                <el-option label="推理" value="推理" />
                <el-option label="恐怖" value="恐怖" />
                <el-option label="情感" value="情感" />
                <el-option label="欢乐" value="欢乐" />
                <el-option label="科幻" value="科幻" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="难度">
              <el-rate v-model="formData.difficulty" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="时长(小时)">
              <el-input-number v-model="formData.duration" :min="1" :max="10" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="最少人数">
              <el-input-number v-model="formData.minPlayers" :min="1" :max="20" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="最多人数">
              <el-input-number v-model="formData.maxPlayers" :min="1" :max="20" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="价格">
              <el-input-number v-model="formData.price" :min="0" :precision="2" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="简介">
          <el-input v-model="formData.description" type="textarea" rows="3" placeholder="请输入剧本简介" />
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

const filterForm = reactive({ type: '', category: '', status: '', keyword: '' })
const tableData = ref([])
const dialogVisible = ref(false)
const dialogTitle = ref('新建剧本')
const formRef = ref(null)

const formData = reactive({
  id: null, name: '', type: '剧本杀', category: '推理', difficulty: 3,
  duration: 4, minPlayers: 4, maxPlayers: 8, price: 98, description: ''
})

const formRules = {
  name: [{ required: true, message: '请输入剧本名称', trigger: 'blur' }],
  type: [{ required: true, message: '请选择类型', trigger: 'change' }]
}

const loadData = () => {
  tableData.value = [
    { id: 1, name: '《星际穿越》', type: '剧本杀', category: '科幻', difficulty: 4, minPlayers: 4, maxPlayers: 8, duration: 4, price: 88, stock: 5, status: 'online' },
    { id: 2, name: '《古墓探险》', type: '剧本杀', category: '恐怖', difficulty: 5, minPlayers: 4, maxPlayers: 6, duration: 5, price: 98, stock: 3, status: 'online' },
    { id: 3, name: '《民国往事》', type: '剧本杀', category: '推理', difficulty: 3, minPlayers: 6, maxPlayers: 10, duration: 4, price: 78, stock: 4, status: 'online' },
    { id: 4, name: '《神秘病房》', type: '密室逃脱', category: '恐怖', difficulty: 4, minPlayers: 2, maxPlayers: 6, duration: 3, price: 68, stock: 2, status: 'offline' }
  ]
}

const handleFilter = () => loadData()
const resetFilter = () => { Object.assign(filterForm, { type: '', category: '', status: '', keyword: '' }); loadData() }

const openDialog = (type, row = null) => {
  dialogTitle.value = type === 'create' ? '新建剧本' : '编辑剧本'
  if (row) Object.assign(formData, row)
  else Object.assign(formData, { id: null, name: '', type: '剧本杀', category: '推理', difficulty: 3, duration: 4, minPlayers: 4, maxPlayers: 8, price: 98, description: '' })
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
  ElMessage.success(`剧本已${row.status === 'online' ? '上架' : '下架'}`)
}

const duplicate = (row) => {
  ElMessageBox.confirm('确定要复制该剧本吗？', '提示').then(() => {
    ElMessage.success('复制成功')
    loadData()
  })
}

const deleteScript = (row) => {
  ElMessageBox.confirm('确定要删除该剧本吗？', '提示', { type: 'warning' }).then(() => {
    ElMessage.success('删除成功')
    loadData()
  })
}

onMounted(() => loadData())
</script>

<style scoped>
.script-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.filter-card { margin-bottom: 20px; }
</style>
