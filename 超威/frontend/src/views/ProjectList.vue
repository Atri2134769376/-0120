<template>
  <!--
    项目管理 (ProjectList)
    业务功能：
    1. 项目查询: 支持按项目名称/代码、状态、位置、维保状态等进行多维度筛选。
    2. 项目列表: 展示所有纳管项目的基础信息，包括启用时间、性质、状态及负责人。
    3. 项目维护: 提供新建项目、编辑项目信息、配置项目权限及删除项目的功能。
    4. 状态管理: 监控项目运行状态（正常/停滞）及维保周期状态（质保期/维保期）。
  -->
  <div class="project-list-page">
    <!-- 1. Page Title Area -->
    <div class="page-title">项目管理</div>

    <!-- 2. Filter Query Area -->
    <div class="filter-area">
      <div class="filter-items">
        <div class="filter-item">
          <label>项目名称 / 代码</label>
          <el-input placeholder="请输入项目名称或代码" class="custom-input" style="width: 220px" />
        </div>
        <div class="filter-item">
          <label>状态</label>
          <el-select placeholder="全部状态" class="custom-select" model-value="" style="width: 160px">
            <el-option label="全部状态" value="" />
            <el-option label="正常" value="normal" />
            <el-option label="停滞" value="stagnant" />
          </el-select>
        </div>
        <div class="filter-item">
          <label>性质</label>
          <el-select placeholder="全部性质" class="custom-select" model-value="" style="width: 160px">
            <el-option label="全部性质" value="" />
            <el-option label="国内" value="domestic" />
            <el-option label="国外" value="foreign" />
          </el-select>
        </div>
        <div class="filter-item">
          <label>维保状态</label>
          <el-select placeholder="全部维保状态" class="custom-select" model-value="" style="width: 160px">
            <el-option label="全部维保状态" value="" />
            <el-option label="质保期" value="warranty" />
            <el-option label="维保期" value="maintenance" />
          </el-select>
        </div>
      </div>
      
      <div class="filter-actions">
        <el-button class="refresh-btn">
          <el-icon><Refresh /></el-icon>
        </el-button>
        <el-button type="primary">查询</el-button>
      </div>
    </div>

    <!-- 3. Action Button Area -->
    <div class="action-area">
      <el-button class="export-btn">
        <el-icon><Download /></el-icon>
        批量导出（4）
      </el-button>
      <el-button type="primary" class="create-btn" @click="handleCreate">
        <el-icon><Plus /></el-icon>
        新建项目
      </el-button>
    </div>

    <!-- 4. Table List Area -->
    <div class="table-section">
      <el-table :data="tableData" style="width: 100%" class="custom-table" header-row-class-name="table-header-row">
        <el-table-column type="selection" width="50" align="center" />
        <el-table-column prop="name" label="项目名称" min-width="150" align="center" />
        <el-table-column prop="code" label="项目代码" min-width="120" align="center" />
        <el-table-column prop="location" label="位置" min-width="150" align="center" />
        <el-table-column prop="startTime" label="启用时间" min-width="120" align="center" />
        <el-table-column prop="nature" label="性质" min-width="80" align="center" />
        <el-table-column prop="status" label="状态" align="center" min-width="100">
          <template #default="scope">
            <span 
              class="status-tag" 
              :class="scope.row.status === '正常' ? 'status-normal' : 'status-stagnant'"
            >
              {{ scope.row.status }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="maintenanceStatus" label="维保状态" align="center" min-width="100" />
        <el-table-column prop="manager" label="项目负责人" min-width="100" align="center" />
        <el-table-column label="操作" align="center" min-width="200">
          <template #default="scope">
            <div class="row-actions">
              <el-button type="primary" class="custom-action-btn" @click="handleEdit(scope.row)">
                <el-icon style="margin-right: 4px"><Edit /></el-icon>编辑
              </el-button>
              <el-button type="warning" class="custom-action-btn">
                <el-icon style="margin-right: 4px"><User /></el-icon>权限
              </el-button>
              <el-button type="danger" class="custom-action-btn">
                <el-icon style="margin-right: 4px"><Delete /></el-icon>删除
              </el-button>
            </div>
          </template>
        </el-table-column>
      </el-table>
    </div>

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

    <!-- 5. Create/Edit Project Dialog -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '修改项目' : '新建项目'"
      width="500px"
      :close-on-click-modal="false"
      class="custom-dialog"
      align-center
    >
      <template #header>
        <div class="dialog-header">
           <el-icon class="back-icon" @click="handleCancel"><Back /></el-icon>
           <span class="dialog-title">{{ isEdit ? '修改项目' : '新建项目' }}</span>
        </div>
      </template>
      <div class="form-container">
        <!-- 1. Project Name -->
        <div class="form-item">
          <div class="form-label">项目名称</div>
          <el-input 
            v-model="form.name" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>

        <!-- 2. Project Code -->
        <div class="form-item">
          <div class="form-label">项目代码</div>
          <el-input 
            v-model="form.code" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>

        <!-- 3. Project Location -->
        <div class="form-item">
          <div class="form-label">项目位置</div>
          <el-input 
            v-model="form.location" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>

        <!-- 4. Project Nature -->
        <div class="form-item">
          <div class="form-label">项目性质</div>
          <el-select v-model="form.nature" placeholder="请输入" class="dialog-input">
            <el-option label="国内" value="国内" />
            <el-option label="国外" value="国外" />
          </el-select>
        </div>

        <!-- 5. Start Date -->
        <div class="form-item">
          <div class="form-label">启用日期</div>
          <el-date-picker
            v-model="form.startTime"
            type="date"
            placeholder="默认使用当前时间"
            class="dialog-input"
            value-format="YYYY-MM-DD"
          />
        </div>

        <!-- 6. Maintenance Status -->
        <div class="form-item">
          <div class="form-label">维保状态</div>
          <el-select v-model="form.maintenanceStatus" placeholder="请输入" class="dialog-input">
            <el-option label="质保期" value="质保期" />
            <el-option label="维保期" value="维保期" />
          </el-select>
        </div>

        <!-- 7. Project Manager -->
        <div class="form-item">
          <div class="form-label">项目负责人</div>
          <el-input 
            v-model="form.manager" 
            placeholder="默认填写创建人" 
            readonly
            class="dialog-input"
          />
        </div>

        <!-- 8. Project Status -->
        <div class="form-item">
          <div class="form-label">项目状态</div>
          <el-select v-model="form.status" placeholder="请输入" class="dialog-input">
            <el-option label="正常" value="正常" />
            <el-option label="停滞" value="停滞" />
          </el-select>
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
import { Refresh, Download, Plus, Edit, User, Delete, Back } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

// --- Dialog State ---
// 控制新建/编辑项目的弹窗显示与表单数据
const dialogVisible = ref(false)
const isEdit = ref(false)
const form = reactive({
  id: null,
  name: '',
  code: '',
  location: '',
  nature: '',
  startTime: '',
  maintenanceStatus: '质保期', // 默认为质保期
  manager: '当前用户', // Mock default user
  status: '正常'
})

const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(100)

// 表单校验逻辑
const isFormValid = computed(() => {
  // Simple validation: just checking if name is present as an example of backend validation
  return !!form.name
})

/**
 * 打开新建项目弹窗
 * 重置表单数据
 */
const handleCreate = () => {
  isEdit.value = false
  form.id = null
  form.name = ''
  form.code = ''
  form.location = ''
  form.nature = ''
  form.startTime = ''
  form.maintenanceStatus = '质保期'
  form.manager = '当前用户'
  form.status = '正常'
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  Object.assign(form, row)
  dialogVisible.value = true
}

const handleConfirm = () => {
  ElMessage.success(isEdit.value ? '修改成功' : '新建成功')
  dialogVisible.value = false
  // Add/Update logic here
}

const handleCancel = () => {
  dialogVisible.value = false
}

const handleSizeChange = (val) => {
  console.log(`${val} items per page`)
}

const handleCurrentChange = (val) => {
  console.log(`current page: ${val}`)
}

const tableData = ref([
  {
    name: '厦门软三项目',
    code: 'FJ-DC-001',
    location: '中国 / 福建',
    startTime: '2020-10-10',
    nature: '国内',
    status: '正常',
    maintenanceStatus: '质保期',
    manager: 'XXX'
  },
  {
    name: '厦门软三项目',
    code: '',
    location: '',
    startTime: '',
    nature: '国外',
    status: '停滞',
    maintenanceStatus: '维保期',
    manager: ''
  }
])
</script>

<style scoped>
.project-list-page {
  background-color: #fff;
  /* padding: 20px; Removed to avoid double padding with Layout */
  display: flex;
  flex-direction: column;
  gap: 20px;
  height: 100%;
  box-sizing: border-box;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

/* 1. Page Title */
.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

/* 2. Filter Area */
.filter-area {
  border: 1px solid #E5E7EB;
  padding: 15px;
  display: flex;
  justify-content: space-between;
  align-items: flex-end; /* Align bottom to match button height */
  border-radius: 4px;
}

.filter-items {
  display: flex;
  gap: 20px;
}

.filter-item {
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 10px;
}

.filter-item label {
  font-size: 14px;
  color: #111827;
  white-space: nowrap;
}

/* Custom Input/Select Styles to match requirement */
:deep(.custom-input .el-input__wrapper),
:deep(.custom-select .el-input__wrapper) {
  background-color: white;
  border: 1px solid #D1D5DB; /* Keep default but explicit */
  border-radius: 4px;
  box-shadow: none !important; /* Remove Element Plus default shadow */
  height: 32px;
}

:deep(.custom-input .el-input__inner),
:deep(.custom-select .el-input__inner) {
  height: 32px;
  font-size: 14px;
}

/* Focus state */
:deep(.custom-input .el-input__wrapper.is-focus),
:deep(.custom-select .el-input__wrapper.is-focus) {
  border-color: #165DFF;
}

.filter-actions {
  display: flex;
  gap: 10px;
}

.refresh-btn {
  background-color: #FFFFFF;
  border: 1px solid #d9d9d9;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  padding: 0;
  color: #606266;
}

/* 3. Action Area */
.action-area {
  display: flex;
  justify-content: space-between;
}

.export-btn {
  background-color: #9CA3AF;
  border: none;
  color: white;
  height: 32px;
  border-radius: 4px;
  font-size: 14px;
  display: flex;
  align-items: center;
  gap: 5px;
}

.create-btn {
  background-color: #165DFF;
  border: none;
  height: 32px;
  border-radius: 4px;
  font-size: 14px;
  display: flex;
  align-items: center;
  gap: 5px;
}

/* 4. Table Area */
.table-section {
  border: 1px solid #E5E7EB;
  border-radius: 4px;
  padding: 8px;
}

.custom-table {
  --el-table-row-hover-bg-color: #F9FAFB;
}

/* Header Styles */
:deep(.table-header-row th) {
  background-color: #F3F4F6 !important;
  color: #6B7280;
  font-weight: 500;
}

:deep(.el-table th.el-table__cell) {
  color: #6B7280;
  font-size: 14px;
}

:deep(.el-table .cell) {
  display: flex;
  align-items: center;
  justify-content: center;
}

:deep(.el-table th .cell) {
  display: inline-flex; /* Fix for header alignment */
}

.header-badge {
  background-color: #FBBF24; /* Yellow */
  color: black;
  font-size: 12px;
  border-radius: 10px; /* Rounded */
  padding: 0 6px;
  margin-left: 5px;
  height: 18px;
  line-height: 18px;
}

/* Row Styles */
:deep(.el-table__row) {
  height: 48px;
}

:deep(.el-table td.el-table__cell) {
  border-bottom: 1px solid #E5E7EB;
  color: #111827;
  font-size: 14px;
}

/* Status Tags */
.status-tag {
  padding: 2px 8px;
  border-radius: 4px;
  color: white;
  font-size: 12px;
}

.status-normal {
  background-color: #36D399; /* Green */
}

.status-stagnant {
  background-color: #A78BFA; /* Purple */
}

/* Action Buttons in Row */
.row-actions {
  display: flex;
  gap: 8px;
  justify-content: center;
  width: 100%;
}

.custom-action-btn {
  height: 28px;
  border-radius: 4px;
  padding: 0 12px;
  font-size: 12px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  /* Colors are handled by type="..." prop (primary, warning, danger) */
}

/* Dialog Styles */
:deep(.custom-dialog) {
  border-radius: 8px;
  background-color: white;
}

:deep(.custom-dialog .el-dialog__header) {
  margin-right: 0;
  padding: 20px;
  padding-bottom: 0;
}

.dialog-header {
  display: flex;
  align-items: center;
  gap: 10px;
}

.back-icon {
  color: #165DFF;
  cursor: pointer;
  font-size: 18px;
}

.dialog-title {
  font-size: 16px;
  font-weight: bold;
  color: #111827;
}

.form-container {
  display: flex;
  flex-direction: column;
  gap: 15px;
  padding: 10px 0;
}

.form-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.form-label {
  width: 80px; /* Adjusted width */
  font-size: 14px;
  color: #111827;
  text-align: left;
  flex-shrink: 0;
}

.dialog-input {
  flex: 1;
}

:deep(.dialog-input .el-input__wrapper),
:deep(.dialog-input .el-select__wrapper) {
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

.confirm-btn {
  background-color: #165DFF;
  border-color: #165DFF;
  color: white;
  width: 100px;
  border-radius: 4px;
}

.cancel-btn {
  background-color: #9CA3AF;
  border-color: #9CA3AF;
  color: white;
  width: 100px;
  border-radius: 4px;
}
</style>
