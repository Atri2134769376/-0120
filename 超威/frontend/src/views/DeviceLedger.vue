<template>
  <div class="device-ledger-page">
    <!-- 1. Header Section -->
    <header class="page-header">
      <div class="header-title">设备台账</div>
      <div class="device-select-wrapper">
        <el-dropdown trigger="click" @command="handleDeviceSelect">
          <el-button type="primary" class="device-select-btn">
            选择设备 <el-icon class="el-icon--right"><ArrowDown /></el-icon>
          </el-button>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="device1">设备 01</el-dropdown-item>
              <el-dropdown-item command="device2">设备 02</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </header>

    <!-- 2. Main Body Section -->
    <div class="main-body">
      <!-- Left: Calendar -->
      <aside class="left-panel">
        <div class="calendar-header">
          <span class="month-title">{{ currentYearMonth }}</span>
          <div class="month-nav">
            <el-icon class="nav-icon" @click="changeMonth(-1)"><ArrowUp /></el-icon>
            <el-icon class="nav-icon" @click="changeMonth(1)"><ArrowDown /></el-icon>
          </div>
        </div>
        <div class="calendar-grid">
          <div class="weekdays-row">
            <div v-for="day in weekdays" :key="day" class="weekday-cell">{{ day }}</div>
          </div>
          <div class="days-grid">
            <div 
              v-for="(date, index) in calendarDays" 
              :key="index" 
              class="day-cell"
              :class="{
                'other-month': !date.isCurrentMonth,
                'current-day': date.isToday,
                'selected-day': date.isSelected
              }"
              @click="selectDate(date)"
            >
              {{ date.day }}
            </div>
          </div>
        </div>
      </aside>

      <!-- Center: Device Info -->
      <section class="center-panel">
        <div class="panel-title">XXXXXXX 自动化设备</div>
        <div class="device-info-content">
          <div class="device-image-box">
            <div class="image-placeholder">
              <!-- Placeholder for actual image -->
              <el-icon size="40" color="#9CA3AF"><Picture /></el-icon>
            </div>
            <div class="image-footer">TH22ZT-1</div>
          </div>
          <div class="device-attributes">
            <div class="attr-item">
              <span class="attr-label">设备类型</span>
              <span class="attr-value">电机</span>
            </div>
            <div class="attr-item">
              <span class="attr-label">设备型号</span>
              <span class="attr-value">fff-100</span>
            </div>
            <div class="attr-item">
              <span class="attr-label">安装时间</span>
              <span class="attr-value">2025.02.12</span>
            </div>
          </div>
        </div>
      </section>

      <!-- Right: Inspection Records -->
      <aside class="right-panel">
        <div class="panel-title">设备巡检记录</div>
        <div class="record-list">
          <div v-for="(record, index) in inspectionRecords" :key="index" class="record-item">
            <div class="record-row">
              <span class="record-time">{{ record.time }}</span>
              <span class="record-person">{{ record.person }}</span>
            </div>
            <div class="record-content">{{ record.content }}</div>
            <div class="record-action">查看图片</div>
          </div>
        </div>
      </aside>
    </div>

    <!-- 3. Bottom: Alarm History Table -->
    <div class="bottom-section">
      <div class="panel-title table-title">告警历史</div>
      <el-table 
        :data="alarmHistory" 
        style="width: 100%" 
        class="custom-table" 
        header-row-class-name="custom-header"
        border
      >
        <el-table-column prop="level" label="告警级别" width="100" align="center">
          <template #default="scope">
            <span 
              class="level-tag" 
              :class="{
                'level-important': scope.row.level === '重要',
                'level-normal': scope.row.level === '一般',
                'level-urgent': scope.row.level === '紧急'
              }"
            >
              {{ scope.row.level }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="content" label="告警内容" min-width="150" />
        <el-table-column prop="time" label="触发时间" width="180" align="center" />
        <el-table-column prop="duration" label="持续时长" width="100" align="center" />
        <el-table-column prop="handler" label="处理人" width="100" align="center" />
        <el-table-column prop="action" label="处理内容" min-width="150" />
        <el-table-column prop="status" label="处理状态" width="100" align="center">
          <template #default="scope">
            <span class="status-tag">{{ scope.row.status }}</span>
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
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { ArrowDown, ArrowUp, Picture } from '@element-plus/icons-vue'
import dayjs from 'dayjs'
import 'dayjs/locale/zh-cn'

dayjs.locale('zh-cn')

const handleDeviceSelect = (command) => {
  ElMessage.info(`选择设备: ${command}`)
}

// --- Calendar Logic ---
const currentDate = ref(dayjs('2014-09-01')) // Initial mock date as per requirement
const selectedDate = ref('2014-09-09') // Mock selected date

const weekdays = ['日', '一', '二', '三', '四', '五', '六']

const currentYearMonth = computed(() => currentDate.value.format('YYYY年 MMMM'))

const changeMonth = (delta) => {
  currentDate.value = currentDate.value.add(delta, 'month')
}

const calendarDays = computed(() => {
  const startOfMonth = currentDate.value.startOf('month')
  const endOfMonth = currentDate.value.endOf('month')
  const startDayOfWeek = startOfMonth.day() // 0 (Sun) to 6 (Sat)
  
  const days = []
  
  // Previous month days
  const prevMonthEnd = startOfMonth.subtract(1, 'day')
  for (let i = startDayOfWeek - 1; i >= 0; i--) {
    days.push({
      day: prevMonthEnd.subtract(i, 'day').date(),
      fullDate: prevMonthEnd.subtract(i, 'day').format('YYYY-MM-DD'),
      isCurrentMonth: false,
      isToday: false,
      isSelected: false
    })
  }
  
  // Current month days
  for (let i = 1; i <= endOfMonth.date(); i++) {
    const dateStr = startOfMonth.date(i).format('YYYY-MM-DD')
    days.push({
      day: i,
      fullDate: dateStr,
      isCurrentMonth: true,
      isToday: false, // You can implement real today check if needed
      isSelected: dateStr === selectedDate.value
    })
  }
  
  // Next month days to fill grid (42 cells usually, or just enough for visual)
  // Request says "4 rows 7 columns". 4*7 = 28. But a month can have 31 days.
  // 4 rows is not enough for most months (needs 5 or 6).
  // "4 行 7 列" might be a strict visual requirement from user, but logically incorrect for a full month view.
  // However, maybe the user means just showing a subset or the specific visual they have in mind.
  // Standard calendar is 6 rows to cover all possibilities.
  // I will generate enough to fill lines, let's say 5 rows (35) or 6 (42).
  // If strict "4 rows" is needed, it would cut off days. I'll stick to standard logic but maybe limit display if CSS restricts height.
  // Let's assume standard grid for functionality.
  
  const remainingCells = 42 - days.length
  const nextMonthStart = endOfMonth.add(1, 'day')
  for (let i = 0; i < remainingCells; i++) {
    days.push({
      day: nextMonthStart.add(i, 'day').date(),
      fullDate: nextMonthStart.add(i, 'day').format('YYYY-MM-DD'),
      isCurrentMonth: false,
      isToday: false,
      isSelected: false
    })
  }
  
  return days
})

const selectDate = (dateObj) => {
  selectedDate.value = dateObj.fullDate
  // Logic to refresh data based on date
}

// --- Mock Data ---
const inspectionRecords = [
  { time: '2021-01-18 12:34', person: '官递进', content: '该设备运行正常' },
  { time: '2021-01-19 09:20', person: '李小明', content: '设备异响已排查' },
  { time: '2021-01-20 14:15', person: '王小花', content: '更换风扇滤网' },
  { time: '2021-01-21 16:00', person: '赵大壮', content: '紧固连接螺栓' }
]

const alarmHistory = [
  { 
    level: '重要', 
    content: '温度超过阈值（当前：）', 
    time: '2025-11-19 10:25:30', 
    duration: '5min', 
    handler: 'XXX', 
    action: 'XXX', 
    status: '已处理' 
  },
  { 
    level: '一般', 
    content: '压力波动超过 10%', 
    time: '2025-11-19', 
    duration: '5min', 
    handler: 'XXX', 
    action: 'XXX', 
    status: '已处理' 
  },
  { 
    level: '紧急', 
    content: '湿度低于阈值（当前：28%）', 
    time: '2025-11-19 10:25:30', 
    duration: '5min', 
    handler: 'XXX', 
    action: 'XXX', 
    status: '已处理' 
  }
]

// --- Pagination Logic ---
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(100)

const handleSizeChange = (val) => {
  console.log(`${val} items per page`)
}

const handleCurrentChange = (val) => {
  console.log(`current page: ${val}`)
}
</script>

<style scoped>
.device-ledger-page {
  height: 100%;
  display: flex;
  flex-direction: column;
  background-color: white;
  padding: 15px;
  gap: 15px;
  box-sizing: border-box;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

/* 1. Header */
.page-header {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.header-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

.device-select-btn {
  background-color: #165DFF;
  color: white;
  height: 36px;
  padding: 0 15px;
  border-radius: 4px;
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  cursor: pointer;
  width: fit-content;
}

/* 2. Main Body */
.main-body {
  display: flex;
  gap: 15px;
  flex: 1; /* occupy remaining height */
  min-height: 0; /* allows children to scroll if needed */
}

/* Left Panel - Calendar */
.left-panel {
  width: 260px; /* Approximate width based on 30px cells * 7 + gaps */
  display: flex;
  flex-direction: column;
  border: 1px solid #E5E7EB;
  padding: 10px;
  border-radius: 4px;
}

.calendar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.month-title {
  font-size: 14px;
  font-weight: bold;
  color: #111827;
}

.month-nav {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.nav-icon {
  font-size: 12px;
  cursor: pointer;
  color: #6B7280;
}

.weekdays-row {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  margin-bottom: 5px;
}

.weekday-cell {
  font-size: 12px;
  color: #6B7280;
  text-align: center;
}

.days-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 1px;
}

.day-cell {
  width: 30px;
  height: 30px;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 14px;
  color: #111827;
  cursor: pointer;
}

.day-cell.other-month {
  color: #9CA3AF;
}

.day-cell.selected-day {
  background-color: #FBBF24;
  color: #111827; /* Black text on yellow as requested */
}

/* Center Panel - Device Info */
.center-panel {
  flex: 1;
  border: 1px solid #E5E7EB;
  padding: 15px;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.panel-title {
  font-size: 14px;
  font-weight: bold;
  color: #111827;
}

.device-info-content {
  display: flex;
  gap: 20px;
}

.device-image-box {
  width: 150px;
  border: 1px solid #165DFF;
  display: flex;
  flex-direction: column;
}

.image-placeholder {
  height: 120px;
  background-color: #F3F4F6;
  display: flex;
  justify-content: center;
  align-items: center;
}

.image-footer {
  height: 24px;
  background-color: white;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 12px;
  color: #6B7280;
  border-top: 1px solid #E5E7EB;
}

.device-attributes {
  display: flex;
  flex-direction: column;
  gap: 10px;
  justify-content: center;
}

.attr-item {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.attr-label {
  font-size: 12px;
  color: #6B7280;
}

.attr-value {
  font-size: 14px;
  color: #111827;
}

/* Right Panel - Inspection Records */
.right-panel {
  width: 300px;
  border: 1px solid #E5E7EB;
  padding: 15px;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.record-list {
  display: flex;
  flex-direction: column;
  gap: 5px;
  overflow-y: auto;
}

.record-item {
  background-color: #F3F4F6;
  padding: 10px;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.record-row {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  color: #6B7280;
}

.record-content {
  font-size: 12px;
  color: #111827;
}

.record-action {
  font-size: 12px;
  color: #165DFF;
  align-self: flex-end;
  cursor: pointer;
}

/* 3. Bottom Section */
.bottom-section {
  height: 250px; /* Fixed height for table area */
  border: 1px solid #E5E7EB;
  padding: 15px;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.table-title {
  margin-bottom: 5px;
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
}

.level-important {
  background-color: #FBBF24;
  color: #111827; /* Yellow background usually needs dark text for contrast, user said "Yellow Label" */
}

.level-normal {
  background-color: #F97316; /* Orange */
  color: white;
}

.level-urgent {
  background-color: #EF4444; /* Red */
  color: white;
}

.status-tag {
  background-color: #36D399; /* Green */
  color: white;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
}
</style>