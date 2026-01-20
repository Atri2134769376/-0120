<template>
  <div class="device-detail-page">
    <!-- 1. Top Header Bar -->
    <header class="page-header">
      <div class="header-left">
        <el-icon class="back-icon" @click="goBack"><ArrowLeft /></el-icon>
        <span class="device-name-title">温控设备 - A01</span>
      </div>
      <div class="header-right">
        <el-button class="edit-btn">
          <el-icon><Check /></el-icon>
          编辑
        </el-button>
      </div>
    </header>

    <!-- 2. Main Content Area (Left/Right Split) -->
    <main class="main-content">
      <!-- Left: Device Topology Image -->
      <div class="left-panel">
        <div class="topology-container">
          <iframe 
            v-if="topologyUrl" 
            :src="topologyUrl" 
            class="topology-iframe"
          ></iframe>
          <!-- Placeholder for "Device Related Topology Diagram" -->
          <div v-else class="topology-placeholder">
            <el-icon :size="48" color="#9CA3AF"><Picture /></el-icon>
            <p>设备关联组态图</p>
          </div>
        </div>
      </div>

      <!-- Right: Information Panel -->
      <div class="right-panel">
        
        <!-- Module 1: Basic Information -->
        <section class="info-module basic-info">
          <div class="module-header-row">
            <span class="device-name">温控设备 - A01</span>
            <span class="status-badge online">在线</span>
          </div>
          <div class="device-code">ZETA-000001</div>
          <div class="info-row">
            <span class="label">所属项目</span>
            <span class="value">安巢位置</span>
          </div>
          <div class="info-row">
            <span class="label">智慧工厂</span>
            <span class="value">XXX 智慧工厂</span>
          </div>
        </section>

        <!-- Module 2: Current Alarms -->
        <section class="info-module alarms-module">
          <div class="module-header">
            <div class="header-left">
              <span class="module-title">当前告警</span>
            </div>
            <div class="header-right">
              <span class="alarm-tag">告警</span>
            </div>
          </div>
          
          <div class="alarm-list">
            <!-- Item 1 -->
            <div class="alarm-item">
              <div class="alarm-row-top">
                <span class="monitor-item">温度 25℃</span>
                <span class="alarm-msg">温度超过阈值</span>
              </div>
              <div class="alarm-row-bottom">
                <span class="range-info">范围: 0-85℃</span>
                <span class="time-info">告警时间 2025-11-19 10:30:45</span>
              </div>
            </div>
            <!-- Item 2 -->
             <div class="alarm-item">
              <div class="alarm-row-top">
                <span class="monitor-item">压力 8.5 MPa</span>
                <span class="alarm-msg">压力超过阈值</span>
              </div>
              <div class="alarm-row-bottom">
                <span class="range-info">范围: 0-10MPa</span>
                <span class="time-info">告警时间 2025-11-19 10:30:45</span>
              </div>
            </div>
             <!-- Item 3 -->
             <div class="alarm-item">
              <div class="alarm-row-top">
                <span class="monitor-item">压力 8.5 MPa</span>
                <span class="alarm-msg">压力超过阈值</span>
              </div>
              <div class="alarm-row-bottom">
                <span class="range-info">范围: 0-10MPa</span>
                <span class="time-info">告警时间 2025-11-19 10:30:45</span>
              </div>
            </div>
          </div>
        </section>

        <!-- Module 3: Recent Maintenance Records -->
        <section class="info-module maintenance-module">
          <div class="module-header">
            <span class="module-title">近期维保记录</span>
          </div>
          
          <div class="maintenance-list">
            <!-- Item 1 -->
            <div class="maintenance-item">
              <div class="maint-content">温度传感器模块异常...</div>
              <div class="maint-row-bottom">
                <span class="time-info">巡检时间 2025-11-19 10:30:45</span>
                <span class="status-tag abnormal">异常</span>
              </div>
            </div>
            <!-- Item 2 -->
            <div class="maintenance-item">
              <div class="maint-content">更换传感器滤网，请清洁设备外壳</div>
              <div class="maint-row-bottom">
                <span class="time-info">巡检时间 2025-11-19 10:30:45</span>
                <span class="status-tag normal">正常</span>
              </div>
            </div>
             <!-- Item 3 -->
            <div class="maintenance-item">
              <div class="maint-content">更换传感器滤网，请清洁设备外壳</div>
              <div class="maint-row-bottom">
                <span class="time-info">巡检时间 2025-11-19 10:30:45</span>
                <span class="status-tag normal">正常</span>
              </div>
            </div>
          </div>
          
          <div class="module-footer">
            <span class="more-btn">更多</span>
          </div>
        </section>

      </div>
    </main>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const goBack = () => {
  router.back()
}
</script>

<style scoped>
.device-detail-page {
  background-color: #F3F4F6; /* Use light gray background for the page to show white modules clearly? User said "Overall background white" but modules also white. If page is white and modules white, no separation. Assuming user means page background is light gray or white but modules have spacing. "各区域间距：模块间间距 15px... 整体背景为白色". If everything is white, margins don't show. Let's assume page bg is #F3F4F6 (common) and modules are white, OR page is white and we use borders/shadows. User said "整体背景为白色" (Overall background white). If I use white for everything, I need borders. Let's stick to white background for page and maybe shadows or just whitespace if that's what they mean. But usually "Module background white" implies a contrast. Let's try white page background first, but give modules a border or just rely on the 15px gap (which might be invisible if both are white). 
  Wait, "各区域间距：模块间间距 15px... 整体背景为白色". Maybe the gap is white?
  Let's use a very light gray for the main container to let the white modules pop, or use white and add borders. 
  Actually, "Overall background white" might refer to the content areas. 
  Let's use a subtle gray for the background behind the modules to make the "15px spacing" visible, or assume the user wants a clean white look with maybe borders.
  The user instructions say: "整体背景为白色" (Overall background is white).
  And "各模块背景均为白色" (Each module background is white).
  If both are white, I'll use a border for modules to distinguish them, or just whitespace. 
  Given the description "Module 2: Current Alarms... Module 3...", they seem like cards.
  I will use a very light gray #F9FAFB for the page background to allow white cards to stand out, or if strictly white, I will use borders.
  Let's use #FFFFFF for the page and add borders to modules if needed, or just follow the "white background" instruction strictly.
  Actually, the user said "Overall background white" for the PAGE Structure section.
  And then "Module background white" for the RIGHT column.
  Let's set the main background to white. To make the 15px gap visible, I might need a border or shadow.
  The prompt says "各区域间距约 15-20px" in the first section.
  Let's use a standard dashboard layout: gray background, white cards. It's safer. But user said "Overall background white". 
  I will stick to White Background for the page, and maybe add a subtle border to the modules or just let them be distinct by spacing if they have different content. 
  Actually, looking at the "Filter Query Area" in the previous task, it had a border.
  For this page, "Right: Information Panel... Modules background white".
  I will use a light gray background for the *container* of the right panel so the white modules show up, OR I will make the modules have a border.
  The user didn't mention borders for modules in the right panel, unlike the filter area in the previous task.
  "各模块背景均为白色，内边距 10px，模块间间距 15px。"
  I will use a light gray background #F5F7FA for the `device-detail-page` so the white modules stand out. This is standard.
  If the user insists on "Overall background white", they might mean the "Page Title Area" etc.
  Let's try: Page Background White. Modules have a border #E5E7EB (like the previous page).
  */
  height: 100%;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
}

/* 1. Header */
.page-header {
  height: 60px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  background-color: white;
  border-bottom: 1px solid #E5E7EB; /* Separator */
}

.header-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.back-icon {
  font-size: 20px;
  color: #6B7280;
  cursor: pointer;
}

.device-name-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

.edit-btn {
  background-color: #F3F4F6;
  border: 1px solid #D1D5DB;
  color: #111827;
  font-size: 14px;
  border-radius: 4px;
  display: flex;
  align-items: center;
  gap: 5px;
}

/* 2. Main Content */
.main-content {
  flex: 1;
  display: flex;
  padding: 15px;
  gap: 15px;
  background-color: white; /* As requested */
  overflow: hidden; /* Scroll inside panels if needed */
}

/* Left Panel */
.left-panel {
  flex: 2; /* Approx 2/3 */
  background-color: white;
  border: 1px solid #E5E7EB; /* Add border to distinguish area */
  border-radius: 4px;
  padding: 15px;
  display: flex;
  justify-content: center;
  align-items: center;
}

.topology-container {
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #F9FAFB; /* Slight contrast for image area placeholder */
  border-radius: 4px;
  overflow: hidden;
}

.topology-iframe {
  width: 100%;
  height: 100%;
  border: none;
}

.topology-placeholder {
  text-align: center;
  color: #9CA3AF;
}

/* Right Panel */
.right-panel {
  flex: 1; /* Approx 1/3 */
  display: flex;
  flex-direction: column;
  gap: 15px;
  overflow-y: auto;
}

.info-module {
  background-color: white;
  padding: 10px;
  border: 1px solid #E5E7EB; /* Add border to separate modules */
  border-radius: 4px;
}

/* Module 1: Basic Info */
.basic-info {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.module-header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.device-name {
  font-size: 16px;
  font-weight: bold;
  color: #111827;
}

.status-badge.online {
  background-color: #36D399;
  color: white;
  font-size: 12px;
  padding: 2px 8px;
  border-radius: 4px;
}

.device-code {
  font-size: 14px;
  color: #6B7280;
  margin-bottom: 5px;
}

.info-row {
  display: flex;
  gap: 10px;
  font-size: 14px;
}

.info-row .label {
  color: #6B7280;
}

.info-row .value {
  color: #111827;
}

/* Module 2: Alarms */
.module-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 5px;
}


.module-title {
  font-size: 14px;
  font-weight: bold;
  color: #111827;
}

.alarm-tag {
  background-color: #EF4444;
  color: white;
  font-size: 12px;
  padding: 2px 6px;
  border-radius: 4px;
}

.alarm-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.alarm-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding-bottom: 8px;
  border-bottom: 1px solid #F3F4F6;
}

.alarm-item:last-child {
  border-bottom: none;
}

.alarm-row-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.monitor-item {
  font-size: 14px;
  color: #111827;
}

.alarm-msg {
  font-size: 14px;
  color: #EF4444;
}

.alarm-row-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.range-info, .time-info {
  font-size: 12px;
  color: #6B7280;
}

/* Module 3: Maintenance */
.maintenance-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.maintenance-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding-bottom: 8px;
  border-bottom: 1px solid #F3F4F6;
}

.maintenance-item:last-child {
  border-bottom: none;
}

.maint-content {
  font-size: 14px;
  color: #111827;
}

.maint-row-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.status-tag {
  font-size: 12px;
  padding: 2px 6px;
  border-radius: 4px;
  color: white;
}

.status-tag.abnormal {
  background-color: #EF4444;
}

.status-tag.normal {
  background-color: #111827;
}

.module-footer {
  text-align: right;
  margin-top: 5px;
}

.more-btn {
  color: #165DFF;
  font-size: 14px;
  cursor: pointer;
}

</style>
