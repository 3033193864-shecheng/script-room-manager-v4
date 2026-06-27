<template>
  <div class="settlement-page">
    <div class="page-header">
      <h2>离场结算</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          新建结算
        </el-button>
      </div>
    </div>

    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="结算日期">
          <el-date-picker v-model="filterForm.date" type="date" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filterForm.status" clearable>
            <el-option label="待结算" value="pending" />
            <el-option label="已结算" value="completed" />
            <el-option label="已退款" value="refunded" />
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
        <el-table-column prop="customerName" label="客户姓名" width="100" />
        <el-table-column prop="customerPhone" label="联系电话" width="120" />
        <el-table-column prop="scriptName" label="剧本/密室" min-width="150" />
        <el-table-column prop="playerCount" label="人数" width="80" />
        <el-table-column prop="unitPrice" label="单价" width="80">
          <template #default="{ row }">¥{{ row.unitPrice }}</template>
        </el-table-column>
        <el-table-column prop="totalAmount" label="总价" width="100">
          <template #default="{ row }">¥{{ row.totalAmount }}</template>
        </el-table-column>
        <el-table-column prop="discount" label="优惠" width="80">
          <template #default="{ row }">-¥{{ row.discount }}</template>
        </el-table-column>
        <el-table-column prop="finalAmount" label="实收" width="100">
          <template #default="{ row }">
            <span style="color: #f56c6c; font-weight: bold;">¥{{ row.finalAmount }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ row.statusText }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('view', row)">详情</el-button>
            <el-button v-if="row.status === 'pending'" type="success" link @click="completeSettlement(row)">结算</el-button>
            <el-button v-if="row.status === 'completed'" type="warning" link @click="refund(row)">退款</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
        <el-form-item label="客户姓名" prop="customerName">
          <el-input v-model="formData.customerName" />
        </el-form-item>
        <el-form-item label="联系电话" prop="customerPhone">
          <el-input v-model="formData.customerPhone" />
        </el-form-item>
        <el-form-item label="剧本/密室" prop="scriptId">
          <el-select v-model="formData.scriptId" style="width: 100%">
            <el-option label="《星际穿越》" :value="1" />
            <el-option label="《古墓探险》" :value="2" />
          </el-select>
        </el-form-item>
        <el-form-item label="人数" prop="playerCount">
          <el-input-number v-model="formData.playerCount" :min="1" :max="20" />
        </el-form-item>
        <el-form-item label="单价" prop="unitPrice">
          <el-input-number v-model="formData.unitPrice" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="优惠金额">
          <el-input-number v-model="formData.discount" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="支付方式">
          <el-select v-model="formData.payMethod" style="width: 100%">
            <el-option label="现金" value="cash" />
            <el-option label="微信支付" value="wechat" />
            <el-option label="支付宝" value="alipay" />
            <el-option label="会员卡" value="member" />
          </el-select>
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="formData.remark" type="textarea" rows="2" />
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
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'

const filterForm = reactive({ date: '', status: '' })
const tableData = ref([])
const dialogVisible = ref(false)
const dialogTitle = ref('新建结算')
const formRef = ref(null)

const formData = reactive({
  id: null, customerName: '', customerPhone: '', scriptId: null,
  playerCount: 1, unitPrice: 98, discount: 0, payMethod: 'wechat', remark: ''
})

const formRules = {
  customerName: [{ required: true, message: '请输入客户姓名', trigger: 'blur' }],
  customerPhone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }]
}

const getStatusType = (status) => {
  const map = { pending: 'warning', completed: 'success', refunded: 'info' }
  return map[status] || 'info'
}

const loadData = () => {
  tableData.value = [
    { id: 1, customerName: '张三', customerPhone: '13800138001', scriptName: '《星际穿越》', playerCount: 6, unitPrice: 88, totalAmount: 528, discount: 30, finalAmount: 498, status: 'pending', statusText: '待结算' },
    { id: 2, customerName: '李四', customerPhone: '13800138002', scriptName: '《古墓探险》', playerCount: 4, unitPrice: 98, totalAmount: 392, discount: 0, finalAmount: 392, status: 'completed', statusText: '已结算' }
  ]
}

const handleFilter = () => loadData()
const resetFilter = () => { filterForm.date = ''; filterForm.status = ''; loadData() }

const openDialog = (type, row = null) => {
  dialogTitle.value = type === 'create' ? '新建结算' : '结算详情'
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

const completeSettlement = (row) => {
  ElMessageBox.confirm('确定要完成结算吗？', '提示').then(() => {
    ElMessage.success('结算成功')
    loadData()
  })
}

const refund = (row) => {
  ElMessageBox.confirm('确定要退款吗？', '提示', { type: 'warning' }).then(() => {
    ElMessage.success('退款成功')
    loadData()
  })
}

onMounted(() => loadData())
</script>

<style scoped>
.settlement-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.filter-card { margin-bottom: 20px; }
</style>
