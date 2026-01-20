<template>
  <div class="device-manager">
    <!-- Left: Device Association Diagram + Header -->
    <div class="left-panel">
      <!-- Header inside the left panel -->
      <div class="panel-header">
        <div class="page-title">设备关联组态图</div>
        <div class="device-select-wrapper">
          <span class="select-label">选择设备</span>
          <el-select v-model="selectedDevice" placeholder="请选择" class="device-select">
            <el-option label="设备名称 1" value="dev1" />
            <el-option label="设备名称 2" value="dev2" />
            <el-option label="设备名称 3" value="dev3" />
          </el-select>
        </div>
      </div>
      
      <!-- Diagram Content -->
      <div class="diagram-container">
        <!-- Placeholder for the Industrial Process Diagram -->
        <div class="diagram-placeholder">
          <div class="diagram-content">
            <el-icon :size="64" color="#d9d9d9"><Picture /></el-icon>
            <div class="diagram-text">工业流程组态图</div>
            <div class="diagram-subtext">
              包含：热媒循环路径（红色/橙色）、冷媒循环路径（蓝色）<br>
              设备：冷却塔、水泵、换热设备等
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Right: Info Panel -->
    <div class="right-panel">
      <!-- Current Alarms Card -->
      <div class="info-card">
        <div class="card-header">
          <span class="card-title">当前告警</span>
          <span class="header-date">2025-10-12</span>
        </div>
        <div class="card-list">
          <div v-for="(alarm, index) in alarmList" :key="index" class="list-item">
            <div class="item-main">
              <div class="item-row">
                <span class="item-name">{{ alarm.name }}</span>
                <span class="alarm-content" style="margin-left: 10px;">{{ alarm.content }}</span>
              </div>
              <div class="item-row">
                <span class="item-time">{{ alarm.time }}</span>
              </div>
            </div>
            <div class="item-action">
              <button class="action-btn alarm-btn">处理告警</button>
            </div>
          </div>
        </div>
        <div class="card-footer">
          <a href="#" class="more-link">更多</a>
        </div>
      </div>

      <!-- Tasks Card -->
      <div class="info-card">
        <div class="card-header">
          <span class="card-title">任务</span>
        </div>
        <div class="card-list">
          <div v-for="(task, index) in taskList" :key="index" class="list-item">
            <div class="item-main">
              <div class="item-row">
                <span class="item-name">{{ task.name }}</span>
              </div>
              <div class="item-row">
                <span class="item-time">{{ task.cycle }}</span>
              </div>
            </div>
            <div class="item-action task-actions">
              <button v-if="task.type === 'view'" class="action-btn task-btn">查看</button>
              <button v-if="task.type === 'process'" class="action-btn task-btn">处理</button>
              <button v-if="task.type === 'audit'" class="action-btn task-btn">审核</button>
            </div>
          </div>
        </div>
        <div class="card-footer">
          <a href="#" class="more-link">更多</a>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const selectedDevice = ref('dev1')

const alarmList = ref([
  { name: '1#冷却塔', content: '温度超过阈值', time: '2025-11-19 10:25:30' },
  { name: '2#循环泵', content: '温度超过阈值', time: '2025-11-19 10:25:30' },
  { name: '1#换热器', content: '温度超过阈值', time: '2025-11-19 10:25:30' },
  { name: '3#压缩机', content: '温度超过阈值', time: '2025-11-19 10:25:30' }
])

const taskList = ref([
  { name: '1#鼓风机季度保养', cycle: '固定间隔(30)天', type: 'view' },
  { name: '2#水泵月度检查', cycle: '固定间隔(30)天', type: 'process' },
  { name: '冷却塔清洗任务', cycle: '固定间隔(30)天', type: 'audit' },
  { name: '阀门紧固专项', cycle: '固定间隔(30)天', type: 'view' }
])
</script>

<style scoped>
* {
  box-sizing: border-box;
}

.device-manager {
  display: flex;
  flex-direction: row;
  height: 100%;
  background-color: #fff;
  font-family: 'Inter', 'Microsoft YaHei', sans-serif;
  overflow: hidden;
  padding: 16px;
  gap: 16px;
}

/* Left Panel */
.left-panel {
  flex: 7;
  display: flex;
  flex-direction: column;
  border: 1px solid #e8e8e8;
  border-radius: 4px;
  background-color: #fff;
  min-height: 0;
}

.panel-header {
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
  border-bottom: 1px solid #e8e8e8;
  flex-shrink: 0;
}

.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
}

.device-select-wrapper {
  display: flex;
  align-items: center;
  gap: 8px;
}

.select-label {
  font-size: 14px;
  color: #909399;
}

.device-select {
  width: 150px;
}

:deep(.el-input__wrapper) {
  background-color: #fff;
  box-shadow: 0 0 0 1px #d9d9d9 inset;
  border-radius: 2px;
}

.diagram-container {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
  min-height: 0;
}

.diagram-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #fff;
}

.diagram-content {
  text-align: center;
  color: #909399;
}

.diagram-text {
  margin-top: 10px;
  font-size: 16px;
  font-weight: bold;
}

.diagram-subtext {
  margin-top: 8px;
  font-size: 12px;
  line-height: 1.5;
  color: #c0c4cc;
}

/* Right Panel: Info Cards */
.right-panel {
  flex: 3;
  display: flex;
  flex-direction: column;
  gap: 16px;
  overflow: hidden;
  min-height: 0;
}

.info-card {
  background-color: #f5f7fa;
  border: 1px solid #e8e8e8;
  border-radius: 4px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  flex: 1;
  min-height: 0;
}

.card-header {
  display: flex;
  flex-direction: column;
  gap: 4px;
  margin-bottom: 12px;
}

.card-title {
  font-size: 16px;
  font-weight: bold;
  color: #333333;
}

.header-date {
  font-size: 12px;
  color: #8c8c8c;
}

.card-list {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
  overflow-y: auto;
  min-height: 0;
}

.list-item {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding-bottom: 8px;
  border-bottom: 1px solid #e8e8e8;
}

.list-item:last-child {
  border-bottom: none;
}

.item-main {
  display: flex;
  flex-direction: column;
  gap: 4px;
  flex: 1;
}

.item-name {
  font-size: 14px;
  color: #333333;
  font-weight: 500;
}

.alarm-content {
  font-size: 14px;
  color: #F53F3F;
}

.item-time {
  font-size: 12px;
  color: #8c8c8c;
}

.item-action {
  display: flex;
  gap: 4px;
  align-items: center;
  margin-left: 8px;
}

.action-btn {
  border: none;
  border-radius: 2px;
  height: 24px;
  font-size: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0 8px;
  transition: opacity 0.3s;
}

.action-btn:hover {
  opacity: 0.8;
}

.alarm-btn {
  background-color: #ff7875; 
  color: white;
  width: 80px;
}

.task-actions {
  flex-wrap: wrap;
  justify-content: flex-end;
  max-width: 130px;
}

.task-btn {
  background-color: #165DFF;
  color: white;
  width: auto;
  min-width: 40px;
}

.card-footer {
  margin-top: 12px;
  text-align: right;
}

.more-link {
  font-size: 12px;
  color: #1890ff;
  text-decoration: none;
}

.more-link:hover {
  text-decoration: underline;
}
</style>