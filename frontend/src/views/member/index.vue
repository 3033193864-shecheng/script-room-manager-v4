<template>
  <div class="member-page">
    <div class="page-header">
      <h2>会员积分管理</h2>
      <div class="header-actions">
        <el-button type="primary" @click="openDialog('create')">
          <el-icon><Plus /></el-icon>
          新建会员
        </el-button>
      </div>
    </div>

    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="搜索">
          <el-input v-model="filterForm.keyword" placeholder="姓名/手机号" clearable />
        </el-form-item>
        <el-form-item label="会员等级">
          <el-select v-model="filterForm.level" placeholder="全部" clearable>
            <el-option label="普通会员" value="normal" />
            <el-option label="银卡会员" value="silver" />
            <el-option label="金卡会员" value="gold" />
            <el-option label="钻石会员" value="diamond" />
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
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="phone" label="手机号" width="130" />
        <el-table-column prop="level" label="等级" width="100">
          <template #default="{ row }">
            <el-tag :type="getLevelType(row.level)">{{ row.levelText }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="points" label="积分" width="100">
          <template #default="{ row }">
            <span style="color: #67c23a;">{{ row.points }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="balance" label="余额" width="100">
          <template #default="{ row }">¥{{ row.balance }}</template>
        </el-table-column>
        <el-table-column prop="totalConsume" label="累计消费" width="120">
          <template #default="{ row }">¥{{ row.totalConsume }}</template>
        </el-table-column>
        <el-table-column prop="visitCount" label="到店次数" width="100" />
        <el-table-column prop="lastVisit" label="最后到店" width="120" />
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === '正常' ? 'success' : 'danger'">{{ row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="220" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openDialog('view', row)">详情</el-button>
            <el-button type="success" link @click="recharge(row)">充值</el-button>
            <el-button type="warning" link @click="changePoints(row)">积分</el-button>
            <el-button type="danger" link @click="toggleStatus(row)">
              {{ row.status === '正常' ? '冻结' : '解冻' }}
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 新建/详情弹窗 -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="700px">
      <el-form ref="formRef" :model="formData" :rules="formRules" label-width="100px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="姓名" prop="name">
              <el-input v-model="formData.name" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="手机号" prop="phone">
              <el-input v-model="formData.phone" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="会员等级" prop="level">
              <el-select v-model="formData.level" style="width: 100%">
                <el-option label="普通会员" value="normal" />
                <el-option label="银卡会员" value="silver" />
                <el-option label="金卡会员" value="gold" />
                <el-option label="钻石会员" value="diamond" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="生日">
              <el-date-picker v-model="formData.birthday" type="date" style="width: 100%" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="备注">
          <el-input v-model="formData.remark" type="textarea" rows="2" />
        </el-form-item>
      </el-form>

      <el-divider v-if="currentMember" content-position="left">会员信息</el-divider>
      <el-descriptions v-if="currentMember" :column="2" border>
        <el-descriptions-item label="当前积分">{{ currentMember.points }}</el-descriptions-item>
        <el-descriptions-item label="账户余额">¥{{ currentMember.balance }}</el-descriptions-item>
        <el-descriptions-item label="累计消费">¥{{ currentMember.totalConsume }}</el-descriptions-item>
        <el-descriptions-item label="到店次数">{{ currentMember.visitCount }}</el-descriptions-item>
      </el-descriptions>

      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <!-- 充值弹窗 -->
    <el-dialog v-model="rechargeDialogVisible" title="会员充值" width="400px">
      <el-form :model="rechargeForm" label-width="80px">
        <el-form-item label="会员">
          <span>{{ currentMember?.name }}</span>
        </el-form-item>
        <el-form-item label="充值金额">
          <el-input-number v-model="rechargeForm.amount" :min="0" :precision="2" style="width: 100%" />
        </el-form-item>
        <el-form-item label="赠送金额">
          <el-input-number v-model="rechargeForm.giftAmount" :min="0" :precision="2" style="width: 100%" />
        </el-form-item>
        <el-form-item label="支付方式">
          <el-select v-model="rechargeForm.payMethod" style="width: 100%">
            <el-option label="现金" value="cash" />
            <el-option label="微信支付" value="wechat" />
            <el-option label="支付宝" value="alipay" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="rechargeDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitRecharge">确定充值</el-button>
      </template>
    </el-dialog>

    <!-- 积分变动弹窗 -->
    <el-dialog v-model="pointsDialogVisible" title="积分变动" width="400px">
      <el-form :model="pointsForm" label-width="80px">
        <el-form-item label="会员">
          <span>{{ currentMember?.name }}</span>
        </el-form-item>
        <el-form-item label="当前积分">
          <span>{{ currentMember?.points }}</span>
        </el-form-item>
        <el-form-item label="变动类型">
          <el-radio-group v-model="pointsForm.type">
            <el-radio label="add">增加</el-radio>
            <el-radio label="subtract">减少</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="积分数量">
          <el-input-number v-model="pointsForm.points" :min="0" style="width: 100%" />
        </el-form-item>
        <el-form-item label="原因">
          <el-input v-model="pointsForm.reason" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="pointsDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitPoints">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'

const filterForm = reactive({ keyword: '', level: '' })
const tableData = ref([])
const dialogVisible = ref(false)
const dialogTitle = ref('新建会员')
const currentMember = ref(null)
const formRef = ref(null)

const rechargeDialogVisible = ref(false)
const rechargeForm = reactive({ amount: 0, giftAmount: 0, payMethod: 'wechat' })

const pointsDialogVisible = ref(false)
const pointsForm = reactive({ type: 'add', points: 0, reason: '' })

const formData = reactive({
  name: '', phone: '', level: 'normal', birthday: '', remark: ''
})

const formRules = {
  name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入手机号', trigger: 'blur' }]
}

const getLevelType = (level) => {
  const map = { normal: 'info', silver: '', gold: 'warning', diamond: 'danger' }
  return map[level] || 'info'
}

const loadData = () => {
  tableData.value = [
    { id: 1, name: '张三', phone: '13800138001', level: 'gold', levelText: '金卡会员', points: 5800, balance: 200, totalConsume: 5800, visitCount: 28, lastVisit: '2024-01-15', status: '正常' },
    { id: 2, name: '李四', phone: '13800138002', level: 'silver', levelText: '银卡会员', points: 2600, balance: 100, totalConsume: 2600, visitCount: 15, lastVisit: '2024-01-14', status: '正常' },
    { id: 3, name: '王五', phone: '13800138003', level: 'diamond', levelText: '钻石会员', points: 12800, balance: 500, totalConsume: 12800, visitCount: 56, lastVisit: '2024-01-15', status: '正常' }
  ]
}

const handleFilter = () => loadData()
const resetFilter = () => { filterForm.keyword = ''; filterForm.level = ''; loadData() }

const openDialog = (type, row = null) => {
  if (type === 'create') {
    dialogTitle.value = '新建会员'
    currentMember.value = null
    Object.assign(formData, { name: '', phone: '', level: 'normal', birthday: '', remark: '' })
  } else {
    dialogTitle.value = '会员详情'
    currentMember.value = row
    Object.assign(formData, row)
  }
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

const recharge = (row) => {
  currentMember.value = row
  rechargeForm.amount = 0
  rechargeForm.giftAmount = 0
  rechargeDialogVisible.value = true
}

const submitRecharge = () => {
  if (rechargeForm.amount <= 0) {
    ElMessage.warning('请输入充值金额')
    return
  }
  ElMessage.success('充值成功')
  rechargeDialogVisible.value = false
  loadData()
}

const changePoints = (row) => {
  currentMember.value = row
  pointsForm.type = 'add'
  pointsForm.points = 0
  pointsForm.reason = ''
  pointsDialogVisible.value = true
}

const submitPoints = () => {
  if (pointsForm.points <= 0) {
    ElMessage.warning('请输入积分数量')
    return
  }
  ElMessage.success('积分变动成功')
  pointsDialogVisible.value = false
  loadData()
}

const toggleStatus = (row) => {
  const action = row.status === '正常' ? '冻结' : '解冻'
  ElMessageBox.confirm(`确定要${action}该会员吗？`, '提示').then(() => {
    ElMessage.success(`${action}成功`)
    loadData()
  })
}

onMounted(() => loadData())
</script>

<style scoped>
.member-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.filter-card { margin-bottom: 20px; }
</style>
