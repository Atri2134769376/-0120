<template>
  <div class="collection-point-config-page">
    <!-- 1. Page Header -->
    <header class="page-header">
      <div class="header-left">
        <el-icon class="back-icon" @click="goBack"><ArrowLeft /></el-icon>
        <span class="header-title">采集点配置</span>
      </div>
      <div class="header-right">
        <el-button type="primary" class="header-btn" @click="handleAddCollectionPoint">
          <el-icon><Plus /></el-icon> 新建采集点
        </el-button>
        <el-button type="primary" class="header-btn" @click="handleSaveAsDefault">
          <el-icon><Plus /></el-icon> 保存为默认
        </el-button>
      </div>
    </header>

    <!-- 2. Filter Section -->
    <div class="filter-section">
      <div class="filter-item">
        <span class="label">设备编号</span>
        <el-input v-model="filters.code" placeholder="请输入" style="width: 200px" />
      </div>
      <div class="filter-item">
        <span class="label">设备名称</span>
        <el-select v-model="filters.name" placeholder="全部类型" style="width: 200px" class="custom-select">
          <el-option label="全部类型" value="" />
        </el-select>
      </div>
      <div class="filter-item">
        <span class="label">设备类型</span>
        <el-select v-model="filters.type" placeholder="全部类型" style="width: 200px" class="custom-select">
          <el-option label="全部类型" value="" />
        </el-select>
      </div>
      <div class="filter-item">
        <span class="label">设备型号</span>
        <el-select v-model="filters.model" placeholder="全部类型" style="width: 200px" class="custom-select">
          <el-option label="全部类型" value="" />
        </el-select>
      </div>
    </div>

    <!-- 3. Collection Point List Section -->
    <div class="collection-list">
      <div v-for="(point, index) in collectionPoints" :key="index" class="collection-block">
        <div class="block-header">
          <span class="point-name">{{ point.name }}</span>
          <div class="block-actions">
            <el-icon class="action-icon" @click="handleEdit(point)"><Edit /></el-icon>
            <el-icon class="action-icon" @click="handleDelete(point)"><Delete /></el-icon>
          </div>
        </div>
        <div class="block-content">
          <div class="indicators-label">采集指标：</div>
          <div class="indicators-grid">
            <div v-for="(indicator, i) in point.indicators" :key="i" class="indicator-card">
              <div class="indicator-name">{{ indicator.name }}</div>
              <div class="indicator-detail">单位:{{ indicator.unit }} | 范围：{{ indicator.range }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 4. Add Collection Point Dialog -->
    <el-dialog
      v-model="dialogVisible"
      title="新增采集点"
      width="450px"
      :close-on-click-modal="false"
      class="custom-dialog"
      align-center
    >
      <template #header>
        <div class="dialog-header">
          <span class="dialog-title">新增采集点</span>
          <el-button type="primary" class="dialog-save-btn" @click="handleSavePoint">
            + 保存采集点
          </el-button>
        </div>
      </template>
      
      <div class="form-container">
        <div class="form-item">
          <div class="form-label">编号</div>
          <el-select v-model="form.code" placeholder="请输入" class="dialog-input" @change="handleCodeChange">
            <el-option label="CODE-001" value="CODE-001" />
            <el-option label="CODE-002" value="CODE-002" />
          </el-select>
        </div>
        <div class="form-item">
          <div class="form-label">名称</div>
          <el-input v-model="form.name" placeholder="请输入" class="dialog-input" />
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ArrowLeft, Plus, Edit, Delete } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()

// --- State ---
const filters = reactive({
  code: 'AAA-1110',
  name: '',
  type: '',
  model: ''
})

const collectionPoints = ref([
  {
    name: '温度传感器 - 01',
    indicators: [
      { name: '温度', unit: '℃', range: '温度 0-60℃' },
      { name: '湿度', unit: '%', range: '湿度 20-80%' }
    ]
  },
  {
    name: '温度传感器 - 02',
    indicators: [
      { name: '温度', unit: '℃', range: '温度 0-60℃' }
    ]
  }
])

const dialogVisible = ref(false)
const form = reactive({
  code: '',
  name: ''
})

// --- Mock Indicator Data for matching ---
const indicatorMap = {
  'CODE-001': [
    { name: '电压', unit: 'V', range: '0-220V' },
    { name: '电流', unit: 'A', range: '0-10A' }
  ],
  'CODE-002': [
    { name: '压力', unit: 'Pa', range: '0-1000Pa' }
  ]
}

// --- Handlers ---
const goBack = () => {
  router.back()
}

const handleAddCollectionPoint = () => {
  form.code = ''
  form.name = ''
  dialogVisible.value = true
}

const handleSaveAsDefault = () => {
  ElMessage.success('已保存为默认配置')
}

const handleEdit = (point) => {
  ElMessage.info(`编辑: ${point.name}`)
}

const handleDelete = (point) => {
  ElMessageBox.confirm('确认删除该采集点吗?', '提示', {
    type: 'warning'
  }).then(() => {
    const index = collectionPoints.value.indexOf(point)
    if (index > -1) {
      collectionPoints.value.splice(index, 1)
      ElMessage.success('删除成功')
    }
  })
}

// Logic: Auto-match indicators based on code
const handleCodeChange = (val) => {
  // In real app, this might fetch data. Here we just wait for save.
  // Or we could auto-fill name if needed.
}

const handleSavePoint = () => {
  if (!form.code || !form.name) {
    ElMessage.warning('请填写完整信息')
    return
  }

  // Auto-match indicators
  const matchedIndicators = indicatorMap[form.code] || []
  
  // Add to list
  collectionPoints.value.push({
    name: form.name,
    indicators: matchedIndicators.length > 0 ? matchedIndicators : [{ name: '默认指标', unit: '-', range: '-' }]
  })
  
  ElMessage.success('保存成功')
  dialogVisible.value = false
}
</script>

<style scoped>
.collection-point-config-page {
  padding: 20px;
  background-color: #fff;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 1. Header */
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.back-icon {
  font-size: 20px;
  cursor: pointer;
  color: #606266;
}

.header-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

.header-right {
  display: flex;
  gap: 10px;
}

.header-btn {
  background-color: #165DFF;
  border-color: #165DFF;
}

/* 2. Filter Section */
.filter-section {
  border: 1px solid #E5E7EB;
  border-radius: 4px;
  padding: 15px;
  display: flex;
  gap: 20px;
  align-items: center;
  flex-wrap: wrap;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 10px;
}

.label {
  font-size: 14px;
  color: #374151;
}

:deep(.custom-select .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
}

/* 3. Collection List */
.collection-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.collection-block {
  border: 1px solid #E5E7EB;
  border-radius: 4px;
  padding: 15px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.block-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #F3F4F6;
  padding-bottom: 10px;
}

.point-name {
  font-size: 16px;
  font-weight: bold;
  color: #111827;
}

.block-actions {
  display: flex;
  gap: 10px;
}

.action-icon {
  cursor: pointer;
  font-size: 16px;
  color: #6B7280;
}

.action-icon:hover {
  color: #165DFF;
}

.block-content {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.indicators-label {
  font-size: 14px;
  font-weight: bold;
  color: #374151;
}

.indicators-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.indicator-card {
  background-color: #F9FAFB; /* Light gray background */
  border: 1px solid #E5E7EB;
  border-radius: 4px;
  padding: 10px 15px;
  display: flex;
  flex-direction: column;
  gap: 5px;
  min-width: 150px;
}

.indicator-name {
  font-size: 14px;
  font-weight: bold;
  color: #111827;
}

.indicator-detail {
  font-size: 12px;
  color: #6B7280;
}

/* 4. Dialog */
:deep(.custom-dialog .el-dialog__header) {
  margin-right: 0;
  padding: 20px;
  padding-bottom: 10px;
  display: flex; /* Hide default? No, user wants custom header layout? */
  /* User says: "Popup Title (Left Top)", "Right Top Action Button". 
     Element Plus default header has title left, close btn right.
     I need to inject the button into the header or use the slot.
  */
}

.dialog-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
}

.dialog-title {
  font-size: 16px;
  font-weight: bold;
  color: #111827;
}

.dialog-save-btn {
  background-color: #165DFF;
  border-color: #165DFF;
}

.form-container {
  display: flex;
  flex-direction: column;
  gap: 15px;
  padding: 10px 0;
}

.form-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-label {
  font-size: 14px;
  color: #374151;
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
</style>