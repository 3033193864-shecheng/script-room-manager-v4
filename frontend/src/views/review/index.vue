<template>
  <div class="review-page">
    <div class="page-header">
      <h2>评价管理</h2>
    </div>

    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="评价类型">
          <el-select v-model="filterForm.type" clearable>
            <el-option label="全部" value="" />
            <el-option label="好评" value="good" />
            <el-option label="中评" value="medium" />
            <el-option label="差评" value="bad" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filterForm.replied" clearable>
            <el-option label="全部" value="" />
            <el-option label="已回复" value="true" />
            <el-option label="待回复" value="false" />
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
        <el-table-column prop="customerName" label="客户" width="100" />
        <el-table-column prop="scriptName" label="剧本/密室" min-width="150" />
        <el-table-column prop="hostName" label="DM" width="100" />
        <el-table-column prop="rating" label="评分" width="100">
          <template #default="{ row }">
            <el-rate v-model="row.rating" disabled text-color="#ff9900" />
          </template>
        </el-table-column>
        <el-table-column prop="content" label="评价内容" min-width="200" show-overflow-tooltip />
        <el-table-column prop="createTime" label="时间" width="160" />
        <el-table-column prop="replied" label="回复状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.replied ? 'success' : 'warning'">
              {{ row.replied ? '已回复' : '待回复' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="viewReview(row)">查看</el-button>
            <el-button type="success" link @click="replyReview(row)">回复</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" title="评价详情" width="600px">
      <div v-if="currentReview" class="review-detail">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="客户">{{ currentReview.customerName }}</el-descriptions-item>
          <el-descriptions-item label="评分">
            <el-rate v-model="currentReview.rating" disabled />
          </el-descriptions-item>
          <el-descriptions-item label="剧本">{{ currentReview.scriptName }}</el-descriptions-item>
          <el-descriptions-item label="DM">{{ currentReview.hostName }}</el-descriptions-item>
          <el-descriptions-item label="时间" :span="2">{{ currentReview.createTime }}</el-descriptions-item>
          <el-descriptions-item label="评价内容" :span="2">{{ currentReview.content }}</el-descriptions-item>
        </el-descriptions>

        <div v-if="currentReview.reply" class="reply-section">
          <h4>商家回复</h4>
          <p>{{ currentReview.reply }}</p>
          <span class="reply-time">{{ currentReview.replyTime }}</span>
        </div>

        <div v-else class="reply-form">
          <h4>回复评价</h4>
          <el-input v-model="replyContent" type="textarea" rows="3" placeholder="请输入回复内容" />
          <el-button type="primary" style="margin-top: 10px;" @click="submitReply">提交回复</el-button>
        </div>
      </div>
      <template #footer>
        <el-button @click="dialogVisible = false">关闭</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'

const filterForm = reactive({ type: '', replied: '' })
const tableData = ref([])
const dialogVisible = ref(false)
const currentReview = ref(null)
const replyContent = ref('')

const loadData = () => {
  tableData.value = [
    { id: 1, customerName: '玩家A', scriptName: '《星际穿越》', hostName: '小明', rating: 5, content: '剧本非常精彩，DM演绎很到位，强烈推荐！', createTime: '2024-01-15 14:30', replied: true, reply: '感谢您的认可，期待下次光临！', replyTime: '2024-01-15 15:00' },
    { id: 2, customerName: '玩家B', scriptName: '《古墓探险》', hostName: '小红', rating: 4, content: '整体不错，场景布置很用心，就是线索有点难找', createTime: '2024-01-15 13:20', replied: false },
    { id: 3, customerName: '玩家C', scriptName: '《民国往事》', hostName: '小刚', rating: 3, content: '中规中矩，剧情还可以再丰富一些', createTime: '2024-01-14 18:45', replied: false }
  ]
}

const handleFilter = () => loadData()
const resetFilter = () => { filterForm.type = ''; filterForm.replied = ''; loadData() }

const viewReview = (row) => {
  currentReview.value = row
  replyContent.value = ''
  dialogVisible.value = true
}

const replyReview = (row) => {
  viewReview(row)
}

const submitReply = () => {
  if (!replyContent.value.trim()) {
    ElMessage.warning('请输入回复内容')
    return
  }
  ElMessage.success('回复成功')
  dialogVisible.value = false
  loadData()
}

onMounted(() => loadData())
</script>

<style scoped>
.review-page { padding: 0; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
.filter-card { margin-bottom: 20px; }

.review-detail { padding: 10px; }
.reply-section { margin-top: 20px; padding: 15px; background: #f5f7fa; border-radius: 4px; }
.reply-section h4 { margin: 0 0 10px 0; }
.reply-section p { margin: 0 0 10px 0; color: #606266; }
.reply-time { font-size: 12px; color: #909399; }
.reply-form { margin-top: 20px; }
.reply-form h4 { margin: 0 0 10px 0; }
</style>
