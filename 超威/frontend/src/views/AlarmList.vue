<template>
  <div class="alarm-list-page">
    <!-- 1. Top Header -->
    <header class="page-header">
      <div class="header-title">告警列表</div>
    </header>

    <!-- 2. Tab Section -->
    <div class="tabs-container">
      <div 
        class="tab-item" 
        :class="{ active: activeTab === 'current' }"
        @click="activeTab = 'current'"
      >
        当前告警
      </div>
      <div 
        class="tab-item" 
        :class="{ active: activeTab === 'history' }"
        @click="activeTab = 'history'"
      >
        历史告警
      </div>
    </div>

    <!-- 3. Filter Section -->
    <div class="filter-section">
      <div class="filter-group">
        <el-select v-model="filters.level" placeholder="全部级别" class="custom-select" size="default">
          <el-option label="全部级别" value="" />
          <el-option label="提醒" value="remind" />
          <el-option label="警告" value="warning" />
          <el-option label="致命" value="fatal" />
        </el-select>
        <el-select v-model="filters.status" placeholder="全部状态" class="custom-select" size="default">
          <el-option label="全部状态" value="" />
          <el-option label="未处理" value="unhandled" />
          <el-option label="已处理" value="handled" />
        </el-select>
        <el-date-picker
          v-model="filters.dateRange"
          type="datetimerange"
          range-separator="至"
          start-placeholder="开始时间"
          end-placeholder="结束时间"
          format="YYYY-MM-DD HH:mm"
          value-format="YYYY-MM-DD HH:mm"
          class="custom-date-range-picker"
          size="default"
        />
      </div>
      
      <div class="filter-actions">
        <div class="refresh-btn">
          <el-icon><Refresh /></el-icon>
        </div>
        <el-button type="primary" class="query-btn">查询</el-button>
      </div>
    </div>

    <!-- 4. Data Table Section -->
    <div class="table-section">
      <el-table 
        :data="currentData" 
        style="width: 100%" 
        class="custom-table" 
        header-row-class-name="custom-header"
        border
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column prop="device" label="告警设备" align="center" />
        <el-table-column prop="level" label="告警级别" align="center">
          <template #default="scope">
            <span 
              class="level-tag" 
              :class="{
                'level-remind': scope.row.level === '提醒',
                'level-warning': scope.row.level === '警告',
                'level-fatal': scope.row.level === '致命'
              }"
            >
              {{ scope.row.level }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="rule" label="规则名称" />
        <el-table-column prop="time" label="触发时间" align="center" />
        <el-table-column prop="duration" label="持续时长" align="center" />
        <el-table-column prop="status" label="处理状态" align="center">
          <template #default="scope">
            <span class="status-tag unhandled">{{ scope.row.status }}</span>
          </template>
        </el-table-column>
        <el-table-column label="操作" align="center">
          <template #default="scope">
            <el-button type="primary" size="small" class="action-btn" @click="handleAlarm(scope.row)">
              处理告警
            </el-button>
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

    <!-- 5. Alarm Handling Dialog -->
    <el-dialog
      v-model="dialogVisible"
      title="告警处理"
      width="400px"
      :show-close="false"
      :close-on-click-modal="false"
      class="alarm-dialog"
      align-center
    >
      <template #header>
        <div class="dialog-title">告警处理</div>
      </template>

      <div class="form-container">
        <!-- 1. Processing Note -->
        <div class="form-item">
          <div class="form-label">处理备注</div>
          <el-input
            v-model="alarmForm.note"
            type="textarea"
            class="dialog-textarea"
            placeholder="请输入"
            resize="none"
          />
        </div>

        <!-- 3. Upload Image/Video -->
        <div class="form-item">
          <div class="form-label">处理图片或视频</div>
          <el-upload
            class="dialog-uploader"
            action="#"
            :auto-upload="false"
            :show-file-list="false"
            :on-change="handleFileChange"
          >
            <div v-if="alarmForm.file" class="file-preview">
              {{ alarmForm.fileName }}
            </div>
            <el-icon v-else class="uploader-icon"><Plus /></el-icon>
          </el-upload>
        </div>

        <!-- 4. Alarm Backoff -->
        <div class="form-item">
          <div class="form-label">处理后告警退避</div>
          <el-select 
            v-model="alarmForm.backoff" 
            class="dialog-select" 
            placeholder="请选择"
            :suffix-icon="ArrowDown"
          >
            <el-option label="15 分钟" value="15min" />
            <el-option label="30 分钟" value="30min" />
            <el-option label="1 小时" value="1h" />
          </el-select>
        </div>

        <!-- 5. Confirm Button -->
        <div class="form-actions">
          <el-button 
            type="primary" 
            class="confirm-btn" 
            :disabled="!isFormValid"
            @click="submitAlarm"
          >
            确认
          </el-button>
          <el-button class="cancel-btn" @click="dialogVisible = false">取消</el-button>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, watch } from 'vue'
import { Refresh, Plus, ArrowDown } from '@element-plus/icons-vue'

const activeTab = ref('current') // 'current' or 'history'
const dialogVisible = ref(false)

const alarmForm = reactive({
  status: 'handled', // Default "已处理"
  note: '',
  file: null,
  fileName: '',
  backoff: '15min' // Default "15 分钟"
})

const isFormValid = computed(() => {
  // Required: Status. Since it has a default, it's technically always valid unless cleared.
  // The requirement says "Processing Status *" is mandatory.
  // "Confirm button... switches to clickable when required fields are filled".
  // Since status and backoff have defaults, and others are optional, it might be always clickable?
  // Or maybe "Processing Note" is required? The prompt says "Processing Status (Required)".
  // Let's assume as long as status is not empty.
  return !!alarmForm.status
})

const filters = reactive({
  level: '', // Default selected as per requirement
  status: '',
  dateRange: []
})

// Mock Data for "Current Alarm"
const currentAlarms = [
  {
    device: 'xxxx 设备',
    level: '提醒',
    rule: '温度超过阈值',
    time: '2025-11-19 10:25:30',
    duration: '5min',
    status: '未处理'
  },
  {
    device: 'xxxx 设备',
    level: '警告',
    rule: '压力波动超过 10%',
    time: '2025-11-19',
    duration: '5min',
    status: '未处理'
  },
  {
    device: 'xxxx 设备',
    level: '致命',
    rule: '湿度低于阈值',
    time: '2025-11-19 10:25:30',
    duration: '5min',
    status: '未处理'
  }
]

// Mock Data for "History Alarm" (Optional, placeholder)
const historyAlarms = []

const currentData = computed(() => {
  const allData = activeTab.value === 'current' ? currentAlarms : historyAlarms
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return allData.slice(start, end)
})

watch(activeTab, () => {
  currentPage.value = 1
})

const handleAlarm = (row) => {
  console.log('Processing alarm:', row)
  // Reset form or set initial values based on row if needed
  alarmForm.status = 'handled'
  alarmForm.note = ''
  alarmForm.file = null
  alarmForm.fileName = ''
  alarmForm.backoff = '15min'
  
  dialogVisible.value = true
}

const handleFileChange = (uploadFile) => {
  alarmForm.file = uploadFile.raw
  alarmForm.fileName = uploadFile.name
}

const submitAlarm = () => {
  console.log('Submitting alarm:', alarmForm)
  // Mock API call
  setTimeout(() => {
    dialogVisible.value = false
    // Show success message (optional)
  }, 500)
}

// Pagination
const currentPage = ref(1)
const pageSize = ref(10)

const total = computed(() => {
  return activeTab.value === 'current' ? currentAlarms.length : historyAlarms.length
})

const handleSizeChange = (val) => {
  console.log('Page size changed:', val)
  pageSize.value = val
}

const handleCurrentChange = (val) => {
  console.log('Current page changed:', val)
  currentPage.value = val
}
</script>

<style scoped>
/* Dialog Styles */
:deep(.alarm-dialog) {
  border-radius: 8px;
  background-color: white;
  box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.15); /* Assuming some shadow */
  border: 1px solid #D1D5DB; /* Light grey border as requested */
  padding: 0; /* Let internal padding handle it if needed, or default element plus */
}

:deep(.alarm-dialog .el-dialog__header) {
  padding: 20px 20px 10px;
  margin: 0;
}

:deep(.alarm-dialog .el-dialog__body) {
  padding: 10px 20px 20px;
}

.dialog-title {
  font-size: 18px; /* 16-18px */
  font-weight: bold;
  color: #111827;
  text-align: left;
}

.form-container {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.form-item {
  display: flex;
  flex-direction: column;
  gap: 5px; /* Label to control spacing */
}

.form-label {
  font-size: 14px;
  color: #111827;
  text-align: left;
}

.required-star {
  color: #EF4444;
}

.dialog-select {
  width: 100%;
}

:deep(.dialog-select .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  height: 32px;
}

.dialog-textarea {
  width: 100%;
}

:deep(.dialog-textarea .el-textarea__inner) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  height: 80px;
  padding: 8px;
  font-size: 14px;
}

:deep(.dialog-textarea .el-textarea__inner::placeholder) {
  color: #9CA3AF;
  text-align: center; /* Placeholder centered */
  line-height: 60px; /* Vertically center roughly */
}

.dialog-uploader {
  width: 100%;
  height: 120px;
  background-color: #F3F4F6;
  border-radius: 4px;
  display: flex;
  justify-content: center;
  align-items: center;
  cursor: pointer;
  overflow: hidden;
}

:deep(.dialog-uploader .el-upload) {
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
}

.uploader-icon {
  font-size: 24px;
  color: #6B7280;
}

.file-preview {
  font-size: 12px;
  color: #6B7280;
  padding: 10px;
  text-align: center;
  word-break: break-all;
}

.form-actions {
  margin-top: 0px; /* Spacing handled by gap */
  display: flex;
  justify-content: center; /* Center buttons */
  gap: 12px;
}

.confirm-btn {
  width: 80px;
  height: 36px;
  font-size: 14px;
  border-radius: 4px;
}

.cancel-btn {
  width: 80px;
  height: 36px;
  font-size: 14px;
  border-radius: 4px;
  background-color: #F2F3F5;
  border: none;
  color: #4E5969;
}

.confirm-btn.is-disabled {
  background-color: #9CA3AF;
  border-color: #9CA3AF;
  color: white;
  opacity: 1; /* Override default opacity */
}

.confirm-btn:not(.is-disabled) {
  background-color: #165DFF;
  border-color: #165DFF;
  color: white;
}

.alarm-list-page {
  display: flex;
  flex-direction: column;
  gap: 15px;
  background-color: white;
  padding: 15px;
  min-height: 100%;
  box-sizing: border-box;
}

.pagination-container {
  padding: 15px;
  display: flex;
  justify-content: flex-end;
}

/* 1. Top Header */
.page-header {
  display: flex;
  align-items: center;
}

.header-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

/* 2. Tabs */
.tabs-container {
  display: flex;
  background-color: #F3F4F6;
  height: 36px;
  border-bottom: 1px solid #E5E7EB; /* Optional separation line if needed, or rely on tab styling */
}

.tab-item {
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  cursor: pointer;
  color: #6B7280;
  border-bottom: 2px solid transparent; /* Placeholder for inactive state underline */
  /* Requirement says: Unactive has grey underline #D1D5DB. 
     Usually tabs have a full bottom border container, and active tab overrides it.
     Let's style individual tab bottom border.
  */
  border-bottom: 2px solid #D1D5DB; 
}

.tab-item.active {
  color: #111827;
  border-bottom: 2px solid #165DFF;
  font-weight: 500;
}

/* 3. Filter Section */
.filter-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  border: 1px solid #E5E7EB;
  border-radius: 4px;
}

.filter-group {
  display: flex;
  gap: 15px;
}

.custom-select {
  width: 160px;
}

:deep(.custom-select .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  height: 32px;
  box-sizing: border-box; /* Ensure border is included in height */
}

/* Specific fix for Date Picker to match height */
:deep(.custom-date-range-picker.el-date-editor) {
  height: 32px;
  width: 320px;
}

:deep(.custom-date-range-picker .el-input__wrapper) {
  padding-left: 10px; /* Adjust padding if needed */
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
}

.filter-actions {
  display: flex;
  gap: 10px;
  align-items: center;
}

.refresh-btn {
  width: 32px;
  height: 32px;
  background-color: #F3F4F6;
  border-radius: 50%;
  display: flex;
  justify-content: center;
  align-items: center;
  cursor: pointer;
  color: #6B7280;
}

.query-btn {
  background-color: #165DFF;
  border-color: #165DFF;
  height: 32px;
  font-size: 14px;
}

/* 4. Table Section */
.table-section {
  border: 1px solid #E5E7EB;
  border-radius: 4px;
}

:deep(.custom-header th.el-table__cell) {
  background-color: #F3F4F6 !important;
  color: #6B7280;
  font-weight: normal;
}

.level-tag {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
  color: white;
  display: inline-block;
}

.level-remind {
  background-color: #165DFF; /* Blue */
}

.level-warning {
  background-color: #F97316; /* Orange */
}

.level-fatal {
  background-color: #EF4444; /* Red */
}

.status-tag {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
  display: inline-block;
}

.status-tag.unhandled {
  background-color: #FBBF24;
  color: #111827;
}

.action-btn {
  background-color: #165DFF;
  border-color: #165DFF;
}
</style>