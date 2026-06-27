<template>
  <div class="inventory-page">
    <div class="page-header">
      <h2>库存管理</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          新增物品
        </el-button>
        <el-button type="success" @click="stockInDialogVisible = true">
          <el-icon><Download /></el-icon>
          入库
        </el-button>
        <el-button type="warning" @click="stockOutDialogVisible = true">
          <el-icon><Upload /></el-icon>
          出库
        </el-button>
      </div>
    </div>

    <!-- 预警提示 -->
    <el-alert
      v-if="alerts.length > 0"
      :title="`${alerts.length} 项物品库存不足或需要采购`"
      type="warning"
      show-icon
      :closable="false"
      style="margin-bottom: 20px;"
    >
      <template #default>
        <el-button type="warning" size="small" @click="showAlerts">查看详情</el-button>
      </template>
    </el-alert>

    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="物品分类">
          <el-select v-model="filterForm.category" placeholder="全部" clearable>
            <el-option label="道具" value="道具" />
            <el-option label="服装" value="服装" />
            <el-option label="线索卡" value="线索卡" />
            <el-option label="消耗品" value="消耗品" />
            <el-option label="设备" value="设备" />
          </el-select>
        </el-form-item>
        <el-form-item label="物品类型">
          <el-select v-model="filterForm.type" placeholder="全部" clearable>
            <el-option label="剧本杀" value="script" />
            <el-option label="密室" value="room" />
          </el-select>
        </el-form-item>
        <el-form-item label="搜索">
          <el-input v-model="filterForm.keyword" placeholder="物品名称" clearable />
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
        <el-table-column prop="name" label="物品名称" min-width="150" />
        <el-table-column prop="category" label="分类" width="100" />
        <el-table-column prop="type" label="类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.type === '剧本杀' ? 'primary' : 'success'">{{ row.type }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="scriptName" label="所属剧本" min-width="120" />
        <el-table-column prop="stock" label="库存" width="80">
          <template #default="{ row }">
            <span :style="{ color: row.stock <= row.minStock ? '#f56c6c' : '#67c23a' }">
              {{ row.stock }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="unit" label="单位" width="60" />
        <el-table-column prop="location" label="存放位置" width="120" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.stock <= row.minStock ? 'danger' : 'success'">
              {{ row.stock <= row.minStock ? '库存不足' : '正常' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('edit', row)">编辑</el-button>
            <el-button type="success" link @click="quickStockIn(row)">入库</el-button>
            <el-button type="warning" link @click="quickStockOut(row)">出库</el-button>
            <el-button type="danger" link @click="deleteItem(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 新增/编辑弹窗 -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
        <el-form-item label="物品名称" prop="name">
          <el-input v-model="formData.name" />
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="分类" prop="category">
              <el-select v-model="formData.category" style="width: 100%">
                <el-option label="道具" value="道具" />
                <el-option label="服装" value="服装" />
                <el-option label="线索卡" value="线索卡" />
                <el-option label="消耗品" value="消耗品" />
                <el-option label="设备" value="设备" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="类型" prop="type">
              <el-select v-model="formData.type" style="width: 100%">
                <el-option label="剧本杀" value="剧本杀" />
                <el-option label="密室" value="密室" />
                <el-option label="通用" value="通用" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="所属剧本">
          <el-select v-model="formData.scriptId" placeholder="选择剧本（可选）" clearable style="width: 100%">
            <el-option label="《星际穿越》" :value="1" />
            <el-option label="《古墓探险》" :value="2" />
            <el-option label="通用" :value="0" />
          </el-select>
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="库存数量">
              <el-input-number v-model="formData.stock" :min="0" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="最低库存">
              <el-input-number v-model="formData.minStock" :min="0" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="单位">
          <el-input v-model="formData.unit" placeholder="如：个、套、件" />
        </el-form-item>
        <el-form-item label="存放位置">
          <el-input v-model="formData.location" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <!-- 批量入库弹窗 -->
    <el-dialog v-model="stockInDialogVisible" title="批量入库" width="500px">
      <el-form :model="stockForm" label-width="100px">
        <el-form-item label="选择物品">
          <el-select v-model="stockForm.items" multiple placeholder="请选择" style="width: 100%">
            <el-option v-for="item in tableData" :key="item.id" :label="item.name" :value="item.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="入库数量">
          <el-input-number v-model="stockForm.count" :min="1" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="stockForm.remark" type="textarea" rows="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="stockInDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitStockIn">确定入库</el-button>
      </template>
    </el-dialog>

    <!-- 批量出库弹窗 -->
    <el-dialog v-model="stockOutDialogVisible" title="批量出库" width="500px">
      <el-form :model="stockForm" label-width="100px">
        <el-form-item label="选择物品">
          <el-select v-model="stockForm.items" multiple placeholder="请选择" style="width: 100%">
            <el-option v-for="item in tableData" :key="item.id" :label="item.name" :value="item.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="出库数量">
          <el-input-number v-model="stockForm.count" :min="1" />
        </el-form-item>
        <el-form-item label="用途">
          <el-select v-model="stockForm.usage" style="width: 100%">
            <el-option label="场次使用" value="session" />
            <el-option label="损坏报废" value="discard" />
            <el-option label="其他" value="other" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="stockOutDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitStockOut">确定出库</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Plus, Download, Upload } from '@element-plus/icons-vue'

const filterForm = reactive({ category: '', type: '', keyword: '' })
const tableData = ref([])
const alerts = ref([])
const dialogVisible = ref(false)
const dialogTitle = ref('新增物品')
const formRef = ref(null)

const stockInDialogVisible = ref(false)
const stockOutDialogVisible = ref(false)
const stockForm = reactive({ items: [], count: 1, remark: '', usage: 'session' })

const formData = reactive({
  id: null, name: '', category: '道具', type: '剧本杀', scriptId: null,
  stock: 0, minStock: 5, unit: '个', location: ''
})

const formRules = {
  name: [{ required: true, message: '请输入物品名称', trigger: 'blur' }],
  category: [{ required: true, message: '请选择分类', trigger: 'change' }]
}

const loadData = () => {
  tableData.value = [
    { id: 1, name: '线索卡A-001', category: '线索卡', type: '剧本杀', scriptName: '《星际穿越》', stock: 5, minStock: 10, unit: '套', location: '道具柜A', status: 'normal' },
    { id: 2, name: '民国服装套装', category: '服装', type: '剧本杀', scriptName: '《民国往事》', stock: 3, minStock: 5, unit: '套', location: '更衣室B', status: 'low' },
    { id: 3, name: '古墓令牌', category: '道具', type: '剧本杀', scriptName: '《古墓探险》', stock: 8, minStock: 5, unit: '个', location: '道具柜B', status: 'normal' },
    { id: 4, name: '电子密码锁', category: '设备', type: '密室', scriptName: '-', stock: 2, minStock: 3, unit: '个', location: '设备室', status: 'low' }
  ]
  alerts.value = tableData.value.filter(t => t.stock <= t.minStock)
}

const handleFilter = () => loadData()
const resetFilter = () => { filterForm.category = ''; filterForm.type = ''; filterForm.keyword = ''; loadData() }

const openDialog = (type, row = null) => {
  dialogTitle.value = type === 'create' ? '新增物品' : '编辑物品'
  if (row) Object.assign(formData, row)
  else Object.assign(formData, { id: null, name: '', category: '道具', type: '剧本杀', scriptId: null, stock: 0, minStock: 5, unit: '个', location: '' })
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

const quickStockIn = (row) => {
  ElMessage.success(`${row.name} 已入库`)
  loadData()
}

const quickStockOut = (row) => {
  ElMessage.success(`${row.name} 已出库`)
  loadData()
}

const submitStockIn = () => {
  if (stockForm.items.length === 0) {
    ElMessage.warning('请选择物品')
    return
  }
  ElMessage.success('入库成功')
  stockInDialogVisible.value = false
  loadData()
}

const submitStockOut = () => {
  if (stockForm.items.length === 0) {
    ElMessage.warning('请选择物品')
    return
  }
  ElMessage.success('出库成功')
  stockOutDialogVisible.value = false
  loadData()
}

const showAlerts = () => {
  ElMessageBox.alert(alerts.value.map(a => `${a.name}: 库存 ${a.stock}, 最低 ${a.minStock}`).join('\n'), '库存预警')
}

const deleteItem = (row) => {
  ElMessage.success('删除成功')
  loadData()
}

onMounted(() => loadData())
</script>

<style scoped>
.inventory-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.header-actions { display: flex; gap: 10px; }
.filter-card { margin-bottom: 20px; }
</style>
