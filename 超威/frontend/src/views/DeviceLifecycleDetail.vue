<template>
  <div class="device-lifecycle-detail">
    <!-- Page Header with Back Button -->
    <div class="detail-header">
      <el-page-header @back="goBack" title="返回">
        <template #content>
          <span class="header-title">设备详情</span>
        </template>
      </el-page-header>
    </div>

    <!-- Main Content Area -->
    <div class="detail-content">
      <!-- Left Column: Basic Info & Navigation -->
      <div class="col-left">
        <!-- Device Selector -->
        <div class="device-selector">
          <el-dropdown trigger="click">
            <el-button type="primary" class="select-btn">
              选择设备 <el-icon class="el-icon--right"><ArrowDown /></el-icon>
            </el-button>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item>温控设备 - A01</el-dropdown-item>
                <el-dropdown-item>温控设备 - B02</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>

        <!-- Time Navigation -->
        <div class="time-nav card-box">
          <div class="year-selector">
            <el-icon class="nav-arrow" @click="changeYear(-1)"><ArrowLeft /></el-icon>
            <span class="year-text">{{ currentYear }}年</span>
            <el-icon class="nav-arrow" @click="changeYear(1)"><ArrowRight /></el-icon>
          </div>
          <div class="month-grid">
            <div 
              v-for="m in 12" 
              :key="m" 
              class="month-item"
              :class="{ active: timelineRecords[m] }"
            >
              {{ m }}月
            </div>
          </div>
        </div>

        <!-- Device Info Card -->
        <div class="device-info-card card-box">
          <div class="info-header">
            <span class="device-name">温控设备 - A01</span>
            <el-tag type="success" size="small" effect="dark">在线</el-tag>
          </div>
          <div class="device-code">ZETA-000001</div>
          
          <div class="device-image-placeholder">
            <el-icon :size="40" color="#909399"><Picture /></el-icon>
            <div>设备示意图</div>
          </div>

          <div class="info-list">
            <div class="info-item">
              <span class="label">所属项目</span>
              <span class="value">智慧工厂</span>
            </div>
            <div class="info-item">
              <span class="label">安装位置</span>
              <span class="value">XXX 智慧工厂</span>
            </div>
            <div class="info-item">
              <span class="label">安装时间</span>
              <span class="value">2025.12.12 12:12</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Middle Column: Health Record Timeline -->
      <div class="col-mid">
        <div class="column-header">设备健康记录</div>
        <div class="timeline-container">
          <el-timeline>
            <el-timeline-item 
              v-for="m in 12" 
              :key="m" 
              placement="top" 
              hide-timestamp 
              :color="timelineRecords[m] ? '#409EFF' : '#E4E7ED'"
              :class="timelineRecords[m] ? 'month-has-data' : 'month-empty'"
            >
              <template #dot>
                <div class="month-dot" :style="{ backgroundColor: timelineRecords[m] ? '#409EFF' : '#E4E7ED' }">
                  {{ m }}月
                </div>
              </template>
              
              <div v-if="timelineRecords[m]" class="timeline-content-wrapper">
                <!-- Loop through multiple records for this month -->
                <div v-for="(record, idx) in timelineRecords[m]" :key="idx" class="timeline-record-group">
                  <!-- Top Meta Row: Time | Handler -->
                  <div class="record-meta-row">
                    <span class="record-time">{{ record.time }}</span>
                    <span v-if="record.duration" class="record-duration">{{ record.duration }}</span>
                    <span class="record-handler">处理人：{{ record.handler }}</span>
                  </div>

                  <!-- Main Card -->
                  <div class="record-main-card">
                    <!-- Left Type Box -->
                    <div class="record-type-box" :class="record.typeClass">
                      {{ record.typeName }}
                    </div>

                    <!-- Right Content -->
                    <div class="record-content-wrapper">
                      <div class="content-text">{{ record.content }}</div>
                      
                      <!-- Middle Actions (like "View Image" or "Diagnostic Content") -->
                      <div class="content-middle-actions" v-if="record.middleAction">
                        <el-button link type="primary" @click="record.middleAction.handler">
                          {{ record.middleAction.label }}
                        </el-button>
                      </div>

                      <!-- Right Actions (Edit/Delete or Status) -->
                      <div class="content-right-actions">
                        <template v-if="record.actions">
                          <el-button 
                            v-for="action in record.actions" 
                            :key="action.label"
                            link 
                            :type="action.type || 'primary'"
                          >
                            {{ action.label }}
                          </el-button>
                        </template>
                        <template v-else-if="record.status">
                          <el-tag :type="record.statusType" size="small">{{ record.status }}</el-tag>
                        </template>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </el-timeline-item>
          </el-timeline>
        </div>
      </div>

      <!-- Right Column: Real-time Alarms & Maintenance -->
      <div class="col-right">
        <!-- Current Alarms -->
        <div class="right-module card-box">
          <div class="module-title">当前告警</div>
          <div class="alarm-list">
            <div class="alarm-item">
              <div class="alarm-label">温度</div>
              <div class="alarm-value-row">
                <span class="val-text">25℃</span>
                <span class="msg-text">温度超过阈值</span>
              </div>
              <div class="alarm-info-row">
                <span class="range-text">范围: 0-85℃</span>
                <span class="time-text">
                   <span class="label">告警时间</span> 2025-11-19 10:30:45
                </span>
              </div>
            </div>

            <div class="alarm-item">
              <div class="alarm-label">压力</div>
              <div class="alarm-value-row">
                <span class="val-text">8.5 MPa</span>
                <span class="msg-text">压力超过阈值</span>
              </div>
              <div class="alarm-info-row">
                <span class="range-text">范围: 0-10MPa</span>
                <span class="time-text">
                   <span class="label">告警时间</span> 2025-11-19 10:30:45
                </span>
              </div>
            </div>
            
             <div class="alarm-item">
              <div class="alarm-label">压力</div>
              <div class="alarm-value-row">
                <span class="val-text">8.5 MPa</span>
                <span class="msg-text">压力超过阈值</span>
              </div>
              <div class="alarm-info-row">
                <span class="range-text">范围: 0-10MPa</span>
                <span class="time-text">
                   <span class="label">告警时间</span> 2025-11-19 10:30:45
                </span>
              </div>
            </div>
          </div>
        </div>

        <!-- Recent Maintenance -->
        <div class="right-module card-box">
          <div class="module-title">近期维保记录</div>
          <div class="maintenance-list">
            <div class="maint-item">
              <div class="maint-content">温度传感器模块异常...</div>
              <div class="maint-meta">
                <span>2025-11-19</span>
                <el-tag type="danger" size="small" effect="dark">异常</el-tag>
              </div>
            </div>
            <div class="maint-item">
              <div class="maint-content">更换传感器滤网...</div>
              <div class="maint-meta">
                <span>2025-11-19</span>
                <el-tag size="small" effect="dark" class="status-normal">正常</el-tag>
              </div>
            </div>
            <div class="maint-item">
              <div class="maint-content">设备外壳清洁保养</div>
              <div class="maint-meta">
                <span>2025-11-19</span>
                <el-tag size="small" effect="dark" class="status-normal">正常</el-tag>
              </div>
            </div>
          </div>
          <div class="module-footer">
            <el-button link type="primary">更多</el-button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const goBack = () => {
  router.back()
}

// Current Year State
const currentYear = ref(2021)

const changeYear = (step) => {
  currentYear.value += step
}

// Mock Data for Timeline Records (Keyed by Year -> Month)
const allRecords = ref({
  2021: {
    1: [
      {
        time: '2021-01-18 12:34',
        handler: '陶陶',
        typeName: '设备维修',
        typeClass: 'type-maintenance',
        content: '由班组成员李四更换了螺丝',
        middleAction: { label: '查看图片', handler: () => {} },
        actions: [
          { label: '编辑', type: 'primary' },
          { label: '删除', type: 'danger' }
        ]
      },
      {
        time: '2021-01-18 10:00',
        handler: '张三',
        typeName: '设备保养',
        typeClass: 'type-maintenance',
        content: '定期清洁设备外壳',
        status: '已完成',
        statusType: 'success'
      }
    ],
    4: [
      {
        time: '2021-04-18 12:34',
        duration: '5min',
        handler: '陶陶',
        typeName: '告警历史',
        typeClass: 'type-alarm',
        content: '故障诊断松动',
        middleAction: { label: '诊断内容', handler: () => {} },
        status: '未处理',
        statusType: 'danger'
      },
      {
        time: '2021-04-18 09:15',
        duration: '10min',
        handler: '系统',
        typeName: '自动告警',
        typeClass: 'type-alarm',
        content: '温度传感器读数异常',
        middleAction: { label: '查看日志', handler: () => {} },
        status: '自动恢复',
        statusType: 'info'
      },
      {
        time: '2021-04-15 14:20',
        handler: '李四',
        typeName: '设备巡检',
        typeClass: 'type-maintenance',
        content: '例行设备巡检正常',
        status: '正常',
        statusType: 'success'
      }
    ]
  }
})

// Computed records for the current year
const timelineRecords = computed(() => {
  return allRecords.value[currentYear.value] || {}
})
</script>

<style scoped>
.device-lifecycle-detail {
  display: flex;
  flex-direction: column; /* Changed for header */
  height: 100%;
  background-color: #fff;
  padding: 10px;
  box-sizing: border-box;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}

.detail-header {
  margin-bottom: 15px;
  flex-shrink: 0;
}

.header-title {
  font-weight: bold;
  font-size: 16px;
}

.detail-content {
  display: flex;
  flex: 1;
  gap: 20px;
  overflow: hidden; /* Important so inner scrolls work */
}

.col-left {
  width: 250px;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.col-mid {
  flex: 1;
  display: flex;
  flex-direction: column;
  border-left: 1px solid #f0f0f0;
  border-right: 1px solid #f0f0f0;
  padding: 0 20px;
  overflow-y: auto; /* Allow scrolling if content is long */
}

.col-right {
  width: 280px;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  gap: 15px;
}

/* Common Card Style */
.card-box {
  background: #fff;
  border: 1px solid #e4e7ed;
  border-radius: 4px;
  padding: 15px;
}

/* Left Column Styles */
.device-selector .select-btn {
  width: 100%;
  display: flex;
  justify-content: space-between;
}

.time-nav {
  text-align: center;
}

.year-selector {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  font-weight: bold;
}

.month-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
}

.month-item {
  font-size: 12px;
  cursor: pointer;
  padding: 4px 0;
  color: #606266;
}

.month-item.active {
  color: #F56C6C;
  border-bottom: 2px solid #F56C6C;
  font-weight: bold;
}

.device-info-card {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.info-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.device-name {
  font-weight: bold;
  font-size: 14px;
}

.device-code {
  color: #909399;
  font-size: 12px;
}

.device-image-placeholder {
  width: 100%;
  aspect-ratio: 1 / 1;
  background-color: #f5f7fa;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  color: #909399;
  font-size: 12px;
  margin: 10px 0;
}

.info-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.info-item {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
}

.info-item .label {
  color: #909399;
}

/* Middle Column Styles */
.column-header {
  font-size: 16px;
  font-weight: bold;
  margin-bottom: 20px;
  padding-top: 5px;
}

.timeline-container {
  padding-right: 10px;
}

/* Timeline Customization */
:deep(.el-timeline-item) {
  /* Default min-height for items (will be overridden by specific classes) */
  min-height: 50px; 
}

/* Specific style for empty months */
:deep(.month-empty) {
  min-height: 70px !important; /* Increased from 50px as requested */
  padding-bottom: 0 !important;
}

/* Specific style for months with data */
:deep(.month-has-data) {
  min-height: 80px; /* More space for content-heavy months */
  padding-bottom: 20px;
}

:deep(.el-timeline-item__tail) {
  left: 14px !important; /* Center the line (2px wide) relative to 30px dot (center 15px) */
  top: 30px !important; /* Start line below the dot */
  height: calc(100% - 30px) !important; /* Line connects dots */
}

/* Fix for last item tail usually being hidden, but we want consistent look? 
   Element Plus hides last tail. If we want it, we need to override. 
   Usually fine to hide. 
*/

:deep(.el-timeline-item__node) {
  left: 0 !important;
  width: 30px !important;
  height: 30px !important;
  display: flex !important;
  justify-content: center !important;
  align-items: center !important;
}

:deep(.el-timeline-item__wrapper) {
  padding-left: 50px !important; /* Add spacing between dot and content */
  top: 0 !important; /* Align content top with dot top */
}

.month-dot {
  background-color: #409EFF;
  color: white;
  border-radius: 50%; /* Circular */
  width: 30px; 
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
  position: relative;
  /* left: 0; Removed left adjustment as we are fixing container padding */
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  flex-shrink: 0; 
  z-index: 2; /* Ensure dot is above line */
}

.timeline-content-wrapper {
  padding-bottom: 20px;
}

.timeline-record-group {
  margin-bottom: 10px;
}

.record-meta-row {
  display: flex;
  gap: 15px;
  color: #909399;
  font-size: 12px;
  margin-bottom: 4px;
  align-items: center;
}

.record-main-card {
  display: flex;
  background: #fff;
  border: 1px solid #ebeef5;
  border-radius: 4px;
  overflow: hidden; /* For the left colored box */
  min-height: 30px;
  box-shadow: 0 1px 2px rgba(0,0,0,0.05);
}

.record-type-box {
  width: 80px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 12px;
  font-weight: bold;
  flex-shrink: 0;
}

.type-maintenance {
  background-color: #64b5b5; /* Teal-ish color from screenshot */
}

.type-alarm {
  background-color: #64b5b5; /* Same color for now, can be different */
}

.record-content-wrapper {
  flex: 1;
  display: flex;
  align-items: center;
  padding: 4px 10px;
  justify-content: space-between;
  font-size: 12px;
}

.content-text {
  font-weight: bold;
  color: #303133;
  margin-right: 15px;
}

.content-middle-actions {
  margin-right: auto; /* Pushes right actions to the end */
}

.content-middle-actions :deep(.el-button) {
  font-size: 12px;
}

.content-right-actions {
  display: flex;
  gap: 10px;
  align-items: center;
}

.content-right-actions :deep(.el-button) {
  font-size: 12px;
}

/* Right Column Styles */
.module-title {
  font-weight: bold;
  margin-bottom: 15px;
  border-left: 3px solid #409EFF;
  padding-left: 8px;
  font-size: 16px; /* Explicitly set to 16px */
}

.alarm-list {
  display: flex;
  flex-direction: column;
  gap: 15px; /* Increased gap */
}

.alarm-item {
  border-bottom: 1px solid #f0f0f0;
  padding-bottom: 15px;
}

.alarm-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.alarm-label {
  font-weight: bold;
  font-size: 16px; /* Same as title */
  color: #303133;
  margin-bottom: 8px;
}

.alarm-value-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.val-text {
  font-size: 16px; /* Same as title */
  font-weight: normal;
  color: #F56C6C; /* Red */
}

.msg-text {
  color: #F56C6C; /* Red */
  font-size: 16px; /* Same as title */
  font-weight: normal;
}

.alarm-info-row {
  display: flex;
  justify-content: space-between;
  font-size: 10px; /* Reduced to 10px */
  color: #909399; /* Gray */
}

.time-text .label {
  color: #C0C4CC;
  margin-right: 4px;
}

.maintenance-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.maint-item {
  border-bottom: 1px solid #ebeef5;
  padding-bottom: 8px;
}

.maint-content {
  font-size: 13px;
  margin-bottom: 5px;
}

.maint-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  color: #909399;
}

.status-normal {
  background-color: #000000;
  border-color: #000000;
  color: #ffffff;
}

.module-footer {
  text-align: center;
  margin-top: 10px;
}
</style>