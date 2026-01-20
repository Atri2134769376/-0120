<template>
  <div class="indicator-type-page">
    <!-- 1. Top Header -->
    <header class="page-header">
      <div class="header-title">指标类型</div>
    </header>

    <!-- 2. Filter Section -->
    <div class="filter-section">
      <div class="filter-left">
        <div class="filter-item">
          <span class="label">采集点编码</span>
          <el-select v-model="filterCode" placeholder="请选择" style="width: 200px">
            <el-option label="风机" value="fan" />
            <el-option label="全部编码" value="all" />
          </el-select>
        </div>
        <div class="filter-item">
          <span class="label">指标名称</span>
          <el-select v-model="filterName" placeholder="请选择" style="width: 200px">
            <el-option label="全部指标" value="all" />
            <el-option label="电压" value="voltage" />
            <el-option label="电流" value="current" />
          </el-select>
        </div>
      </div>
      <div class="filter-right">
        <el-button :icon="Refresh" circle class="refresh-btn" @click="handleRefresh" />
        <el-button type="primary" class="search-btn" @click="handleSearch">查询</el-button>
      </div>
    </div>

    <!-- 3. Operation Section -->
    <div class="operation-section">
      <el-button class="export-btn" @click="handleExport">
        <el-icon><Download /></el-icon> 批量导出（4）
      </el-button>
      <el-button type="primary" class="add-btn" @click="handleAddIndicator">
        <el-icon><Plus /></el-icon> 新建指标
      </el-button>
    </div>

    <!-- 4. Table Section -->
    <div class="table-section">
      <el-table 
        :data="tableData" 
        style="width: 100%" 
        border
        header-row-class-name="custom-header"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column prop="code" label="采集点编码" />
        <el-table-column prop="name" label="指标名称" />
        <el-table-column prop="unit" label="单位" />
        <el-table-column prop="range" label="范围" />
        <el-table-column label="操作" width="180" align="center">
          <template #default="scope">
            <el-button type="primary" size="small" @click="handleEdit(scope.row)">
              <el-icon><Edit /></el-icon> 编辑
            </el-button>
            <el-button type="danger" size="small" @click="handleDelete(scope.row)">
              <el-icon><Delete /></el-icon> 删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 5. Pagination Section -->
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

    <!-- 6. New Indicator Dialog -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '编辑指标' : '新建指标'"
      width="450px"
      :close-on-click-modal="false"
      class="custom-dialog"
      align-center
    >
      <div class="form-container">
        <div class="form-item">
          <div class="form-label">采集点编码</div>
          <el-input 
            v-model="form.code" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>
        <div class="form-item">
          <div class="form-label">指标名称</div>
          <el-input 
            v-model="form.name" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>
        <div class="form-item">
          <div class="form-label">单位</div>
          <el-input 
            v-model="form.unit" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>
        <div class="form-item">
          <div class="form-label">范围</div>
          <el-input 
            v-model="form.range" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>
      </div>
      <template #footer>
        <div class="dialog-footer">
          <el-button 
            type="primary" 
            @click="handleSave" 
            class="confirm-btn"
            :disabled="!isFormValid"
          >
            保存
          </el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { Refresh, Search, Plus, Download, Edit, Delete } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// --- Filter State ---
const filterCode = ref('fan')
const filterName = ref('all')

// --- Dialog State ---
const dialogVisible = ref(false)
const isEdit = ref(false)
const form = reactive({
  id: null,
  code: '',
  name: '',
  unit: '',
  range: ''
})

const isFormValid = computed(() => {
  return !!form.code && !!form.name && !!form.unit && !!form.range
})

const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(100)

// --- Table Data ---
const tableData = reactive([
  {
    id: 1,
    code: '电源 - 1',
    name: '电压',
    unit: 'V',
    range: '0-220'
  },
  {
    id: 2,
    code: '电源 - 2',
    name: '电流',
    unit: 'I',
    range: '0-100'
  }
])

// --- Methods ---
const handleRefresh = () => {
  filterCode.value = 'fan'
  filterName.value = 'all'
  ElMessage.success('刷新成功')
}

const handleSearch = () => {
  ElMessage.success('查询成功')
}

const handleExport = () => {
  ElMessage.success('正在导出...')
}

const handleAddIndicator = () => {
  isEdit.value = false
  form.id = null
  form.code = ''
  form.name = ''
  form.unit = ''
  form.range = ''
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  form.id = row.id
  form.code = row.code
  form.name = row.name
  form.unit = row.unit
  form.range = row.range
  dialogVisible.value = true
}

const handleSave = () => {
  if (isEdit.value) {
    // Update existing
    const index = tableData.findIndex(item => item.id === form.id)
    if (index !== -1) {
      tableData[index] = { ...form }
      ElMessage.success('编辑成功')
    }
  } else {
    // Add new
    tableData.push({
      id: Date.now(),
      code: form.code,
      name: form.name,
      unit: form.unit,
      range: form.range
    })
    ElMessage.success('新建指标成功')
  }
  dialogVisible.value = false
}

const handleDelete = (row) => {
  ElMessageBox.confirm(
    '确认删除该指标吗?',
    '警告',
    {
      confirmButtonText: '确认',
      cancelButtonText: '取消',
      type: 'warning',
    }
  )
    .then(() => {
      const index = tableData.findIndex(item => item.id === row.id)
      if (index !== -1) {
        tableData.splice(index, 1)
        ElMessage.success('删除成功')
      }
    })
    .catch(() => {})
}

const handleSelectionChange = (val) => {
  console.log('Selection:', val)
}

const handleSizeChange = (val) => {
  console.log(`${val} items per page`)
  // TODO: Reload data with new page size
}

const handleCurrentChange = (val) => {
  console.log(`current page: ${val}`)
  // TODO: Reload data for new page
}
</script>

<style scoped>
.indicator-type-page {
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

.page-header {
  margin-bottom: 0;
}

.header-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

/* Filter Section */
.filter-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  border: 1px solid #E5E7EB; /* Light gray border */
  border-radius: 4px;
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

.refresh-btn {
  background-color: #F3F4F6;
  border: 1px solid #D1D5DB;
  color: #606266;
}

.search-btn {
  /* Removed manual color */
}

/* Operation Section */
.operation-section {
  display: flex;
  justify-content: space-between;
}

.export-btn {
  background-color: #9CA3AF; /* Gray background as requested */
  border: none;
  color: white;
}

.add-btn {
  background-color: #165DFF;
  border-color: #165DFF;
}

/* Table Section */
.table-section {
  border: 1px solid #E5E7EB;
  border-radius: 4px;
}

:deep(.custom-header th.el-table__cell) {
  background-color: #F3F4F6 !important;
  color: #374151;
  font-weight: 500;
  height: 48px;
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
  gap: 15px;
  padding: 10px 0;
}

.form-item {
  display: flex;
  flex-direction: column; /* Vertical alignment inside item as per common practice, but user said "Label + Input" */
  gap: 8px;
}

/* User specified vertical arrangement of 4 form items, but usually label and input are vertical or horizontal.
   User input says: "Form Item 1: 'Code' + Input Box".
   Let's stick to a clean vertical stack of items, where each item has label above or beside.
   Given the "Vertical arrangement of 4 form items", I will stack the items vertically.
   Inside each item, I'll place the label above the input for better fit in 450px width, or side-by-side.
   Let's check previous code. Previous was side-by-side centered.
   Let's do vertical stack of (Label + Input).
*/

.form-label {
  font-size: 14px;
  color: #111827;
  text-align: left;
}

.dialog-input {
  width: 100%;
}

:deep(.dialog-input .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
}

.dialog-footer {
  display: flex;
  justify-content: center;
  padding-bottom: 10px;
}

.confirm-btn {
  background-color: #165DFF;
  border-color: #165DFF;
  color: white;
  width: 100%; /* Full width or specific width? "Blue Save Button" usually implies main action */
  /* User didn't specify width, but said "Blue Save Button... rounded 4px". Let's make it look good. */
  width: 120px; 
}
</style>
