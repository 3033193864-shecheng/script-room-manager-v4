<template>
  <div class="booking-page">
    <!-- 页面标题和操作 -->
    <div class="page-header">
      <h2>预约场次管理</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          新建预约
        </el-button>
        <el-button @click="refreshData">
          <el-icon><Refresh /></el-icon>
          刷新
        </el-button>
      </div>
    </div>

    <!-- 筛选条件 -->
    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="预约日期">
          <el-date-picker
            v-model="filterForm.date"
            type="date"
            placeholder="选择日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filterForm.status" placeholder="全部状态" clearable>
            <el-option label="待确认" value="pending" />
            <el-option label="已确认" value="confirmed" />
            <el-option label="已完成" value="completed" />
            <el-option label="已取消" value="cancelled" />
          </el-select>
        </el-form-item>
        <el-form-item label="搜索">
          <el-input
            v-model="filterForm.keyword"
            placeholder="搜索客户/电话/剧本"
            clearable
            style="width: 200px"
          />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleFilter">查询</el-button>
          <el-button @click="resetFilter">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 数据表格 -->
    <el-card class="table-card">
      <el-table :data="tableData" stripe v-loading="loading">
        <el-table-column prop="id" label="编号" width="80" />
        <el-table-column prop="customerName" label="客户姓名" width="100" />
        <el-table-column prop="customerPhone" label="联系电话" width="120" />
        <el-table-column prop="scriptName" label="剧本/密室" min-width="150" />
        <el-table-column prop="roomName" label="房间" width="100" />
        <el-table-column prop="bookingDate" label="预约日期" width="120" />
        <el-table-column prop="bookingTime" label="预约时间" width="100" />
        <el-table-column prop="playerCount" label="人数" width="80" />
        <el-table-column prop="totalAmount" label="金额" width="100">
          <template #default="{ row }">
            ¥{{ row.totalAmount }}
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ row.statusText }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="remark" label="备注" min-width="150" show-overflow-tooltip />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('view', row)">查看</el-button>
            <el-button type="success" link @click="openDialog('edit', row)">编辑</el-button>
            <el-button
              v-if="row.status === 'pending'"
              type="warning"
              link
              @click="confirmBooking(row)"
            >
              确认
            </el-button>
            <el-button
              v-if="row.status !== 'cancelled' && row.status !== 'completed'"
              type="danger"
              link
              @click="cancelBooking(row)"
            >
              取消
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="pagination">
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.size"
          :total="pagination.total"
          :page-sizes="[10, 20, 50, 100]"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </el-card>

    <!-- 新建/编辑弹窗 -->
    <el-dialog
      v-model="dialogVisible"
      :title="dialogTitle"
      width="600px"
      @close="handleDialogClose"
    >
      <el-form
        ref="formRef"
        :model="formData"
        :rules="formRules"
        label-width="100px"
      >
        <el-form-item label="客户姓名" prop="customerName">
          <el-input v-model="formData.customerName" placeholder="请输入客户姓名" />
        </el-form-item>
        <el-form-item label="联系电话" prop="customerPhone">
          <el-input v-model="formData.customerPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="剧本/密室" prop="scriptId">
          <el-select v-model="formData.scriptId" placeholder="请选择" style="width: 100%">
            <el-option label="《星际穿越》" :value="1" />
            <el-option label="《古墓探险》" :value="2" />
            <el-option label="《民国往事》" :value="3" />
          </el-select>
        </el-form-item>
        <el-form-item label="房间" prop="roomId">
          <el-select v-model="formData.roomId" placeholder="请选择" style="width: 100%">
            <el-option label="星际舱A" :value="1" />
            <el-option label="古墓厅" :value="2" />
            <el-option label="民国会馆" :value="3" />
          </el-select>
        </el-form-item>
        <el-form-item label="预约日期" prop="bookingDate">
          <el-date-picker
            v-model="formData.bookingDate"
            type="date"
            placeholder="选择日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="预约时间" prop="bookingTime">
          <el-time-picker
            v-model="formData.bookingTime"
            placeholder="选择时间"
            format="HH:mm"
            value-format="HH:mm"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="人数" prop="playerCount">
          <el-input-number v-model="formData.playerCount" :min="1" :max="20" />
        </el-form-item>
        <el-form-item label="金额" prop="totalAmount">
          <el-input-number v-model="formData.totalAmount" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="formData.remark" type="textarea" rows="3" placeholder="请输入备注" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitLoading">
          确定
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus, Refresh } from '@element-plus/icons-vue'

// 筛选表单
const filterForm = reactive({
  date: '',
  status: '',
  keyword: ''
})

// 分页
const pagination = reactive({
  page: 1,
  size: 10,
  total: 0
})

// 表格数据
const tableData = ref([])
const loading = ref(false)

// 弹窗
const dialogVisible = ref(false)
const dialogTitle = ref('新建预约')
const dialogType = ref('create')
const submitLoading = ref(false)
const formRef = ref(null)

// 表单数据
const formData = reactive({
  id: null,
  customerName: '',
  customerPhone: '',
  scriptId: null,
  roomId: null,
  bookingDate: '',
  bookingTime: '',
  playerCount: 1,
  totalAmount: 0,
  remark: ''
})

// 表单验证规则
const formRules = {
  customerName: [{ required: true, message: '请输入客户姓名', trigger: 'blur' }],
  customerPhone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }],
  scriptId: [{ required: true, message: '请选择剧本/密室', trigger: 'change' }],
  roomId: [{ required: true, message: '请选择房间', trigger: 'change' }],
  bookingDate: [{ required: true, message: '请选择预约日期', trigger: 'change' }],
  bookingTime: [{ required: true, message: '请选择预约时间', trigger: 'change' }],
  playerCount: [{ required: true, message: '请输入人数', trigger: 'blur' }]
}

// 获取状态标签类型
const getStatusType = (status) => {
  const typeMap = {
    pending: 'warning',
    confirmed: 'success',
    completed: 'info',
    cancelled: 'danger'
  }
  return typeMap[status] || 'info'
}

// 获取状态文本
const getStatusText = (status) => {
  const textMap = {
    pending: '待确认',
    confirmed: '已确认',
    completed: '已完成',
    cancelled: '已取消'
  }
  return textMap[status] || status
}

// 加载数据
const loadData = async () => {
  loading.value = true
  try {
    // 模拟数据
    tableData.value = [
      {
        id: 1,
        customerName: '张三',
        customerPhone: '13800138001',
        scriptName: '《星际穿越》',
        roomName: '星际舱A',
        bookingDate: '2024-01-15',
        bookingTime: '14:00',
        playerCount: 6,
        totalAmount: 588,
        status: 'pending',
        statusText: '待确认',
        remark: '老客户'
      },
      {
        id: 2,
        customerName: '李四',
        customerPhone: '13800138002',
        scriptName: '《古墓探险》',
        roomName: '古墓厅',
        bookingDate: '2024-01-15',
        bookingTime: '15:00',
        playerCount: 4,
        totalAmount: 392,
        status: 'confirmed',
        statusText: '已确认',
        remark: ''
      }
    ]
    pagination.total = tableData.value.length
  } catch (error) {
    ElMessage.error('加载数据失败')
  } finally {
    loading.value = false
  }
}

// 刷新数据
const refreshData = () => {
  loadData()
  ElMessage.success('刷新成功')
}

// 筛选
const handleFilter = () => {
  pagination.page = 1
  loadData()
}

// 重置筛选
const resetFilter = () => {
  filterForm.date = ''
  filterForm.status = ''
  filterForm.keyword = ''
  handleFilter()
}

// 分页
const handleSizeChange = (size) => {
  pagination.size = size
  loadData()
}

const handleCurrentChange = (page) => {
  pagination.page = page
  loadData()
}

// 打开弹窗
const openDialog = (type, row = null) => {
  dialogType.value = type
  if (type === 'create') {
    dialogTitle.value = '新建预约'
    resetForm()
  } else if (type === 'edit') {
    dialogTitle.value = '编辑预约'
    Object.assign(formData, row)
  } else if (type === 'view') {
    dialogTitle.value = '预约详情'
    Object.assign(formData, row)
  }
  dialogVisible.value = true
}

// 重置表单
const resetForm = () => {
  formData.id = null
  formData.customerName = ''
  formData.customerPhone = ''
  formData.scriptId = null
  formData.roomId = null
  formData.bookingDate = ''
  formData.bookingTime = ''
  formData.playerCount = 1
  formData.totalAmount = 0
  formData.remark = ''
}

// 关闭弹窗
const handleDialogClose = () => {
  resetForm()
}

// 提交表单
const handleSubmit = async () => {
  if (!formRef.value) return
  await formRef.value.validate((valid) => {
    if (valid) {
      submitLoading.value = true
      setTimeout(() => {
        ElMessage.success(dialogType.value === 'create' ? '创建成功' : '更新成功')
        dialogVisible.value = false
        loadData()
        submitLoading.value = false
      }, 500)
    }
  })
}

// 确认预约
const confirmBooking = (row) => {
  ElMessageBox.confirm('确定要确认该预约吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'info'
  }).then(() => {
    ElMessage.success('预约已确认')
    loadData()
  })
}

// 取消预约
const cancelBooking = (row) => {
  ElMessageBox.confirm('确定要取消该预约吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    ElMessage.success('预约已取消')
    loadData()
  })
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.booking-page {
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
  font-size: 20px;
  color: #303133;
}

.header-actions {
  display: flex;
  gap: 10px;
}

.filter-card {
  margin-bottom: 20px;
}

.table-card {
  margin-bottom: 20px;
}

.pagination {
  display: flex;
  justify-content: flex-end;
  margin-top: 20px;
}
</style>
