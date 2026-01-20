<template>
  <div class="device-model-page">
    <!-- 1. Filter Section -->
    <div class="filter-section">
      <div class="filter-left">
        <div class="filter-item">
          <span class="label">设备类型</span>
          <el-select v-model="filterType" placeholder="请选择" style="width: 200px">
            <el-option label="风机" value="fan" />
            <el-option label="全部类型" value="all" />
          </el-select>
        </div>
        <div class="filter-item">
          <span class="label">设备型号</span>
          <el-select v-model="filterModel" placeholder="请选择" style="width: 200px">
            <el-option label="全部型号" value="all" />
            <el-option label="FJ-DC-001" value="FJ-DC-001" />
          </el-select>
        </div>
      </div>
      <div class="filter-right">
        <el-button :icon="Refresh" circle @click="handleRefresh" />
        <el-button type="primary" @click="handleSearch">查询</el-button>
      </div>
    </div>

    <!-- 2. Operation Section -->
    <div class="operation-section">
      <el-button class="export-btn" @click="handleExport">
        <el-icon><Download /></el-icon> 批量导出（4）
      </el-button>
      <el-button type="primary" @click="handleAddType">
        <el-icon><Plus /></el-icon> 新增设备类型
      </el-button>
    </div>

    <!-- 3. Table Section -->
    <div class="table-section">
      <el-table 
        :data="tableData" 
        style="width: 100%" 
        border
        header-row-class-name="custom-header"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column prop="type" label="设备类型" />
        <el-table-column prop="model" label="设备型号" />
        <el-table-column prop="collectionConfig" label="采集点配置" align="center">
          <template #default="scope">
            <span :class="getStatusClass(scope.row.collectionConfig)">
              {{ scope.row.collectionConfig }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="alarmConfig" label="告警规则配置" align="center">
          <template #default="scope">
            <span :class="getStatusClass(scope.row.alarmConfig)">
              {{ scope.row.alarmConfig }}
            </span>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" align="center">
          <template #default="scope">
            <el-button type="primary" size="small" @click="handleEdit(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="handleDelete(scope.row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <div class="pagination-container">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :page-sizes="[10, 20, 50, 100]"
          :background="true"
          layout="total, sizes, prev, pager, next, jumper"
          :total="total"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </div>
    <!-- 4. New Device Type Dialog -->
    <el-dialog
      v-model="dialogVisible"
      title="新增设备类型"
      width="450px"
      :close-on-click-modal="false"
      class="custom-dialog"
      align-center
    >
      <div class="form-container">
        <div class="form-item">
          <div class="form-label">设备类型</div>
          <el-input 
            v-model="form.type" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>
        <div class="form-item">
          <div class="form-label">设备型号</div>
          <el-input 
            v-model="form.model" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>
      </div>
      <template #footer>
        <div class="dialog-footer">
          <el-button 
            type="primary" 
            @click="handleConfirm" 
            class="confirm-btn"
            :disabled="!isFormValid"
          >
            确认
          </el-button>
          <el-button @click="handleCancel" class="cancel-btn">返回</el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { Refresh, Search, Plus, Download } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// --- Filter State ---
const filterType = ref('fan')
const filterModel = ref('all')

// --- Dialog State ---
const dialogVisible = ref(false)
const form = reactive({
  type: '',
  model: ''
})

const isFormValid = computed(() => {
  return !!form.type && !!form.model
})

// Pagination
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(100)

const handleSizeChange = (val) => {
  console.log(`${val} items per page`)
}

const handleCurrentChange = (val) => {
  console.log(`current page: ${val}`)
}

// --- Table Data ---
const tableData = reactive([
  {
    id: 1,
    type: '风机',
    model: 'FJ-DC-001',
    collectionConfig: '已设置',
    alarmConfig: '已设置'
  },
  {
    id: 2,
    type: '厦门软三项目',
    model: 'FJ-DC-001',
    collectionConfig: '已设置',
    alarmConfig: '未设置'
  }
])

// --- Methods ---
const handleRefresh = () => {
  filterType.value = 'fan'
  filterModel.value = 'all'
  ElMessage.success('刷新成功')
}

const handleSearch = () => {
  ElMessage.success('查询成功')
}

const handleExport = () => {
  ElMessage.success('正在导出...')
}

const handleAddType = () => {
  form.type = ''
  form.model = ''
  dialogVisible.value = true
}

const handleConfirm = () => {
  // Simulate backend validation/submission
  if (form.type && form.model) {
      ElMessage.success('新增设备类型成功')
      dialogVisible.value = false
      // Add to tableData for demo
      tableData.push({
          id: Date.now(),
          type: form.type,
          model: form.model,
          collectionConfig: '未设置',
          alarmConfig: '未设置'
      })
  }
}

const handleCancel = () => {
  dialogVisible.value = false
}

const handleEdit = (row) => {
  ElMessage.info(`编辑: ${row.type} - ${row.model}`)
}

const handleDelete = (row) => {
  ElMessageBox.confirm(
    '确认删除该设备型号配置吗?',
    '警告',
    {
      confirmButtonText: '确认',
      cancelButtonText: '取消',
      type: 'warning',
    }
  )
    .then(() => {
      ElMessage.success('删除成功')
    })
    .catch(() => {})
}

const handleSelectionChange = (val) => {
  console.log('Selection:', val)
}

const getStatusClass = (status) => {
  if (status === '已设置') return 'status-configured'
  if (status === '未设置') return 'status-unconfigured'
  return ''
}
</script>

<style scoped>
.device-model-page {
  display: flex;
  flex-direction: column;
  gap: 20px;
  background-color: white;
  padding: 20px;
  min-height: 100%;
  box-sizing: border-box;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

/* Filter Section */
.filter-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.filter-left {
  display: flex;
  gap: 20px;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 10px;
}

.label {
  font-size: 14px;
  color: #111827;
}

.filter-right {
  display: flex;
  gap: 10px;
}

/* Operation Section */
.operation-section {
  display: flex;
  justify-content: space-between;
}

.export-btn {
  background-color: #F3F4F6;
  border: 1px solid #D1D5DB;
  color: #374151;
}

/* Table Section */
.table-section {
  border: 1px solid #E5E7EB;
  border-radius: 4px;
}

:deep(.custom-header th.el-table__cell) {
  background-color: #F9FAFB !important;
  color: #374151;
  font-weight: 500;
}

.status-configured {
  color: #165DFF; /* Blue */
}

.status-unconfigured {
  color: #9CA3AF; /* Gray or maybe Red/Orange depending on preference, sticking to gray/default for 'unconfigured' unless specified */
}

/* Dialog Styles */
:deep(.custom-dialog) {
  border-radius: 8px;
  background-color: white;
}

:deep(.custom-dialog .el-dialog__header) {
    margin-right: 0;
    text-align: center; 
    font-weight: bold;
}

.form-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding: 10px 0; /* Adjusted padding */
}

.form-item {
  display: flex;
  align-items: center;
  gap: 8px;
  justify-content: center; /* Center content */
}

.form-label {
  width: 70px; /* Fixed width for alignment */
  font-size: 14px;
  color: #111827;
  text-align: left;
}

.dialog-input {
  width: 300px;
}

:deep(.dialog-input .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
}

.dialog-footer {
    display: flex;
    justify-content: center;
    gap: 20px;
    padding-bottom: 10px;
}

.cancel-btn {
  background-color: #9CA3AF;
  border-color: #9CA3AF;
  color: white;
  width: 100px;
  border-radius: 4px;
}

.confirm-btn {
  background-color: #165DFF;
  border-color: #165DFF;
  color: white;
  width: 100px;
  border-radius: 4px;
}

.confirm-btn.is-disabled {
  background-color: #9CA3AF !important;
  border-color: #9CA3AF !important;
  opacity: 1;
}
</style>
