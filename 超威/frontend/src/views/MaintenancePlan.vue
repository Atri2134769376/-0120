<template>
  <div class="maintenance-plan-container">
    <!-- 1. Top Title Area -->
    <div class="page-header">
      <h1 class="page-title">维保计划</h1>
    </div>

    <!-- 2. Filter Query Area -->
    <div class="filter-section">
      <div class="filter-controls">
        <div class="filter-item">
          <span class="filter-label">设备名称</span>
          <el-select
            v-model="filters.deviceName"
            placeholder="请输入设备名称..."
            class="filter-select"
            filterable
            clearable
          >
            <el-option label="设备 A" value="Device A" />
            <el-option label="设备 B" value="Device B" />
          </el-select>
        </div>
        <div class="filter-item">
          <span class="filter-label">设备类型</span>
          <el-select
            v-model="filters.deviceType"
            placeholder="全部类型"
            class="filter-select"
            clearable
          >
            <el-option label="全部类型" value="" />
            <el-option label="类型 A" value="Type A" />
            <el-option label="类型 B" value="Type B" />
          </el-select>
        </div>
        
        <div class="filter-buttons">
      <el-button class="refresh-btn" :icon="Refresh" circle @click="handleRefresh" />
      <el-button type="primary" class="search-btn" @click="handleSearch">
        查询
      </el-button>
    </div>
      </div>
    </div>

    <!-- 3. Operation Button Area -->
    <div class="operation-section">
      <el-button type="primary" class="publish-btn" @click="handleAddPlan">
        发布计划
      </el-button>
    </div>

    <!-- 4. Data Table Area -->
    <div class="table-section">
      <el-table
        :data="tableData"
        style="width: 100%;"
        height="100%"
        :header-cell-style="{ background: '#F3F4F6', color: '#111827', height: '48px', fontWeight: 'bold' }"
        :row-style="{ height: '48px', color: '#111827' }"
      >
        <el-table-column prop="name" label="计划名称" min-width="200" align="left" />
        <el-table-column prop="cycle" label="维保周期" min-width="160" align="center" />
        <el-table-column prop="objectType" label="维保对象" min-width="160" align="center">
          <template #default="scope">
             <el-tooltip
                v-if="scope.row.objectType === 'specific'"
                effect="dark"
                placement="top"
                :show-after="200"
                popper-class="device-tooltip"
              >
                <template #content>
                   <div style="max-width: 300px; line-height: 1.5;">
                     1# 鼓风机, 2# 循环泵
                   </div>
                </template>
                <span style="cursor: pointer; border-bottom: 1px dashed #666;">指定设备 ({{ scope.row.deviceCount }})</span>
              </el-tooltip>
              <span v-else>所有设备</span>
          </template>
        </el-table-column>
        <el-table-column prop="nextDate" label="下次执行时间" width="160" align="center" />
        <el-table-column label="状态" width="100" align="center">
          <template #default="scope">
            <el-switch
              v-model="scope.row.status"
              :active-value="1"
              :inactive-value="0"
              style="--el-switch-on-color: #165DFF; --el-switch-off-color: #D1D5DB"
            />
          </template>
        </el-table-column>
        <el-table-column label="操作" width="110" align="center">
          <template #default="scope">
            <el-button link type="primary" @click="handleEdit(scope.row)">编辑</el-button>
            <el-button link type="danger" @click="handleDelete(scope.row)">删除</el-button>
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

    <!-- 5. New Maintenance Plan Dialog -->
    <el-dialog
      v-model="dialogVisible"
      width="500px"
      :close-on-click-modal="false"
      class="custom-dialog"
      align-center
      :show-close="false"
    >
      <template #header>
        <div class="dialog-header">
          <el-icon class="back-icon" @click="handleCloseDialog"><Back /></el-icon>
          <span class="dialog-title">{{ isEdit ? '编辑维保计划' : '新增维保计划' }}</span>
        </div>
      </template>

      <div class="form-container">
        <!-- Maintenance Start Time -->
        <div class="form-item horizontal-layout">
          <div class="form-label">维保开始时间</div>
          <el-date-picker
            v-model="form.startTime"
            type="date"
            placeholder="请输入"
            class="dialog-input"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </div>

        <!-- Maintenance Device -->
        <div class="form-item">
          <div class="form-label">维保设备</div>
          <div class="radio-group-container">
            <el-radio-group v-model="form.deviceScope">
              <el-radio label="all">所有设备</el-radio>
              <el-radio label="specified">指定设备</el-radio>
            </el-radio-group>
            <el-select
              v-if="form.deviceScope === 'specified'"
              v-model="form.specifiedDevice"
              placeholder="请选择设备"
              class="nested-input"
              multiple
              filterable
            >
              <el-option
                v-for="item in deviceOptions"
                :key="item.value"
                :label="item.label"
                :value="item.value"
              />
            </el-select>
          </div>
        </div>

        <!-- Person in Charge -->
        <div class="form-item">
          <div class="form-label">负责人</div>
          <el-select v-model="form.manager" placeholder="请输入" class="dialog-input">
            <el-option label="李四" value="李四" />
            <el-option label="张三" value="张三" />
          </el-select>
        </div>

        <!-- Notification -->
        <div class="form-item notification-item">
          <el-checkbox v-model="form.notify">维保工单创建时邮件通知负责人</el-checkbox>
        </div>

        <!-- Maintenance Cycle -->
        <div class="form-item">
          <div class="form-label">维保周期</div>
          <div class="radio-group-container">
            <el-radio-group v-model="form.cycleType">
              <el-radio label="single">单次</el-radio>
              <el-radio label="fixed">
                固定间隔
                <span v-if="form.cycleType === 'fixed'" class="inline-cycle-input" @click.stop>
                  <el-input v-model="form.cycleDays" class="cycle-input" />
                  <span class="unit-text">天</span>
                </span>
              </el-radio>
            </el-radio-group>
          </div>
        </div>
      </div>

      <template #footer>
        <div class="dialog-footer">
          <el-button class="footer-btn save-btn" @click="handleSave">保存</el-button>
          <el-button class="footer-btn close-btn" @click="handleCloseDialog">关闭</el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { Refresh, Back } from '@element-plus/icons-vue'

// --- State ---
const filters = reactive({
  deviceName: '',
  deviceType: ''
})

const dialogVisible = ref(false)
const isEdit = ref(false)

const deviceOptions = ref([
  { label: '设备 A', value: 'Device A' },
  { label: '设备 B', value: 'Device B' },
  { label: '设备 C', value: 'Device C' },
  { label: '设备 D', value: 'Device D' },
  { label: '设备 E', value: 'Device E' }
])

const form = reactive({
  startTime: '',
  deviceScope: 'all',
  specifiedDevice: [],
  manager: '',
  notify: true,
  cycleType: 'fixed',
  cycleDays: '180'
})

const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(100)

const tableData = ref([
  {
    id: 1,
    name: '1# 鼓风机季度保养',
    cycle: '固定间隔(30)天',
    objectType: 'all',
    deviceCount: 0,
    nextDate: '2025-12-01',
    status: 1
  },
  {
    id: 2,
    name: '风机专项维护',
    cycle: '单次',
    objectType: 'specific',
    deviceCount: 5,
    nextDate: '2025-11-25',
    status: 1
  },
  {
    id: 3,
    name: '冷却塔季度保养',
    cycle: '固定间隔(90)天',
    objectType: 'specific',
    deviceCount: 2,
    nextDate: '2026-01-15',
    status: 0
  }
])

// --- Handlers ---

const handleRefresh = () => {
  filters.deviceName = ''
  filters.deviceType = ''
  ElMessage.success('已刷新')
}

const handleSizeChange = (val) => {
  console.log(`${val} items per page`)
}

const handleCurrentChange = (val) => {
  console.log(`current page: ${val}`)
}

const handleSearch = () => {
  ElMessage.success('查询完成')
}

const handleAddPlan = () => {
  isEdit.value = false
  resetForm()
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  // Populate form with row data (mock logic)
  form.startTime = row.nextDate // Using nextDate as startTime for mock
  form.manager = '张三' // Mock manager
  
  if (row.objectType === 'all') {
    form.deviceScope = 'all'
    form.specifiedDevice = []
  } else {
    form.deviceScope = 'specified'
    // Mock multiple devices selection
    form.specifiedDevice = ['Device A', 'Device B']
  }
  
  if (row.cycle === '单次') {
    form.cycleType = 'single'
  } else {
    form.cycleType = 'fixed'
    form.cycleDays = '180'
  }
  
  dialogVisible.value = true
}

const handleSave = () => {
  // Simple validation check
  if (!form.startTime || !form.manager) {
    ElMessage.warning('请填写完整信息')
    return
  }
  
  if (form.deviceScope === 'specified' && form.specifiedDevice.length === 0) {
    ElMessage.warning('请选择维保设备')
    return
  }
  
  ElMessage.success(isEdit.value ? '维保计划变更成功' : '新增维保计划成功')
  dialogVisible.value = false
}

const handleCloseDialog = () => {
  dialogVisible.value = false
}

const resetForm = () => {
  form.startTime = ''
  form.deviceScope = 'all'
  form.specifiedDevice = []
  form.manager = ''
  form.notify = true
  form.cycleType = 'fixed'
  form.cycleDays = '180'
}
</script>

<style scoped>
.maintenance-plan-container {
  padding: 20px;
  background-color: #fff;
  height: 100%;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  box-sizing: border-box;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
  flex-shrink: 0;
}

/* 1. Header */
.page-header {
  margin-bottom: 15px;
  flex-shrink: 0;
}

.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
  margin: 0;
  text-align: left;
}

/* 2. Filter Section */
.filter-section {
  border: 1px solid #E5E7EB;
  padding: 15px;
  margin-bottom: 15px;
  background-color: white;
  border-radius: 4px;
}

.filter-controls {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 15px;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.filter-label {
  font-size: 14px;
  color: #374151;
  white-space: nowrap;
}

.filter-select {
  width: 200px;
}

:deep(.filter-select .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
}

.filter-buttons {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-left: auto;
}

.refresh-btn {
  background-color: #F3F4F6;
  border: none;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  padding: 0;
  color: #6B7280;
}

.search-btn {
  background-color: #165DFF;
  border-color: #165DFF;
  color: white;
  border-radius: 4px;
  height: 32px;
  padding: 0 20px;
}

/* 3. Operation Section */
.operation-section {
  margin-bottom: 15px;
  text-align: left;
}

.publish-btn {
  background-color: #165DFF;
  border-color: #165DFF;
  color: white;
  border-radius: 4px;
}

/* 4. Table Section */
.table-section {
  border: 1px solid #E5E7EB;
  padding: 8px;
  border-radius: 4px;
  flex: 1;
  min-height: 0;
  overflow: hidden;
}

:deep(.table-header-row th) {
  background-color: #F3F4F6 !important;
  color: #111827;
  font-weight: 600;
}

:deep(.el-table__row) {
  height: 48px;
}

.action-btn {
  background-color: #165DFF;
  color: white;
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 12px;
  height: auto;
}
.action-btn:hover {
  color: white;
  opacity: 0.9;
}

/* 5. Dialog Styles */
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
  flex-direction: column; /* Vertical stacking as per vertical form description, but label usually separate */
  /* Wait, "Vertical arrangement of form items". 
     "Form item details: Label (14px black text) ... Control ..." 
     This implies Label is above Control? 
     Or Label left, Control right? 
     "Item spacing about 15px". 
     "Form items: Label + Input". 
     Usually "Vertical arrangement" refers to the list of items. 
     Within an item, let's assume vertical (Label above) or horizontal (Label left)? 
     "Form item details ... Label ... Control ..." 
     The description for "New Device Type" in previous turn was "Label + Input horizontal layout".
     Here, "Body: Vertical arrangement of form items". It doesn't explicitly say "Label above".
     However, standard mobile/narrow forms often put label above. 
     But let's look at "Maintenance Device": Radio buttons + Input.
     If I put label on left, it might be tight.
     Let's assume Label on top or Left with fixed width. 
     Let's try Label on Top for clarity given the complexity of Radio+Input.
     Actually, looking at the previous "Device Model" dialog, I used Label Left.
     Let's stick to Label Left if possible, or Top if controls are complex.
     "Label: 'Maintenance Start Time' ... Control: Single line input".
     I will use Label Left (width ~100px) for consistency unless it looks bad.
     Wait, "Vertical arrangement of form items" usually means Item 1 is above Item 2.
     I'll use `flex-direction: column` for the container, and `row` for each item.
  */
  gap: 8px;
  align-items: flex-start; /* If using column layout for label/input */
}

.form-item.horizontal-layout {
  flex-direction: row;
  align-items: center;
}

.form-item.horizontal-layout .form-label {
  margin-bottom: 0;
  margin-right: 12px;
  white-space: nowrap;
  min-width: 90px;
}


/* Let's use Label Top for this one as it seems more robust for "Radio + Input" combo */
.form-label {
  font-size: 14px;
  color: #111827;
  margin-bottom: 4px;
}

.dialog-input {
  width: 100%;
}

:deep(.dialog-input .el-input__wrapper),
:deep(.dialog-input .el-select__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
}

.radio-group-container {
  display: flex;
  flex-direction: column;
  gap: 10px;
  width: 100%;
}

.nested-input {
  width: 100%;
  margin-top: 5px;
}

:deep(.nested-input .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
}

.notification-item {
  flex-direction: row;
  align-items: center;
}

.cycle-input-container {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-top: 5px;
}

.cycle-input {
  width: 80px;
}

.inline-cycle-input {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-left: 10px;
}

:deep(.cycle-input .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
}

.unit-text {
  font-size: 14px;
  color: #111827;
}

.dialog-footer {
  display: flex;
  justify-content: center;
  gap: 20px;
  padding-bottom: 10px;
}

.footer-btn {
  background-color: white;
  border: 1px solid #D1D5DB; /* Light gray border */
  color: #606266; /* Default text color, maybe black? User says "White text"? No. */
  /* User says: "Save button: Light gray border, white background, 14px text". 
     It doesn't specify text color, but usually on white bg it's black/gray.
     "Close button: Style same as Save". 
     So both are white buttons with gray borders.
  */
  width: 80px;
  border-radius: 4px;
}
.footer-btn:hover {
  background-color: #F9FAFB;
  color: #165DFF;
  border-color: #165DFF;
}

</style>