<template>
  <div class="device-create-page">
    <!-- 1. Header -->
    <header class="page-header">
      <div class="header-left" @click="goBack">
        <el-icon class="back-icon"><ArrowLeft /></el-icon>
        <span class="page-title">新建设备</span>
      </div>
    </header>

    <!-- 2. Main Content Area (Split into Left and Right) -->
    <main class="content-container">
      <!-- Left: Basic Information -->
      <div class="left-panel">
        <div class="panel-header">
          <span class="panel-title">基础信息</span>
        </div>
        <el-form 
          ref="formRef"
          :model="formData"
          :rules="rules"
          label-width="120px"
          class="device-form"
          label-position="right"
        >
          <!-- 1. Device Code -->
          <el-form-item label="设备编号" prop="code">
            <el-input v-model="formData.code" placeholder="请输入" class="custom-input" />
          </el-form-item>

          <!-- 2. Device Name -->
          <el-form-item label="设备名称" prop="name">
            <el-input v-model="formData.name" placeholder="请输入" class="custom-input" />
          </el-form-item>

          <!-- 3. Device Type -->
          <el-form-item label="设备类型" prop="type">
            <el-select v-model="formData.type" placeholder="请输入" class="custom-select">
              <el-option label="风机" value="fan" />
              <el-option label="压缩机" value="compressor" />
              <el-option label="泵站" value="pump" />
            </el-select>
          </el-form-item>

          <!-- 4. Device Model -->
          <el-form-item label="设备型号" prop="model">
            <el-select v-model="formData.model" placeholder="请输入" class="custom-select">
              <el-option label="ZETA-000001" value="ZETA-000001" />
              <el-option label="CT-2023X" value="CT-2023X" />
            </el-select>
          </el-form-item>

          <!-- 5. Install Location -->
          <el-form-item label="安装位置" prop="location">
            <el-input v-model="formData.location" placeholder="请输入" class="custom-input" />
          </el-form-item>

          <!-- 6. Device Power -->
          <el-form-item label="设备功率" prop="power">
            <el-input v-model="formData.power" placeholder="请输入" class="custom-input">
              <template #append>kW·h</template>
            </el-input>
          </el-form-item>

          <!-- 7. Processing Capacity -->
          <el-form-item label="处理能力" prop="capacity">
            <el-input v-model="formData.capacity" placeholder="请输入" class="custom-input">
               <template #append>m³/h</template>
            </el-input>
          </el-form-item>

          <!-- 8. Install Time -->
          <el-form-item label="设备安装时间" prop="installTime">
            <el-date-picker
              v-model="formData.installTime"
              type="date"
              placeholder="输入设备安装时间"
              class="custom-date-picker"
              style="width: 300px"
            />
          </el-form-item>

          <!-- 9. Topology Embed -->
          <el-form-item label="组态图嵌入" prop="topology">
            <el-input v-model="formData.topology" placeholder="请输入组态图链接" class="custom-input" />
          </el-form-item>

          <!-- 10. Device Image -->
          <el-form-item label="设备图片" prop="image">
            <el-upload
              class="image-uploader"
              action="#"
              :auto-upload="false"
              :show-file-list="false"
              :on-change="handleImageChange"
            >
              <img v-if="imageUrl" :src="imageUrl" class="uploaded-image" />
              <div v-else class="upload-placeholder">
                <el-icon class="upload-icon"><Plus /></el-icon>
                <div class="upload-text">上传图标</div>
              </div>
            </el-upload>
          </el-form-item>

        </el-form>
      </div>

      <!-- Right: Inspection Items -->
      <div class="right-panel">
        <div class="panel-header">
          <span class="panel-title">设备点检内容</span>
          <el-button type="primary" link icon="Plus" @click="addInspectionItem">新增点检项目</el-button>
        </div>
        
        <div class="inspection-list">
          <div v-if="inspectionItems.length === 0" class="empty-state">
            暂无点检项目，请点击右上角添加
          </div>
          <div v-else v-for="(item, index) in inspectionItems" :key="index" class="inspection-item-card">
            <div class="card-header">
              <span class="item-index">#{{ index + 1 }}</span>
              <div class="card-actions">
                <el-switch 
                  v-model="item.status" 
                  inline-prompt 
                  active-text="启用" 
                  inactive-text="停用"
                  style="--el-switch-on-color: #165DFF; --el-switch-off-color: #D1D5DB"
                />
                <el-button type="danger" link icon="Delete" @click="removeInspectionItem(index)"></el-button>
              </div>
            </div>
            
            <div class="card-body">
              <div class="inline-form-row">
                <el-input 
                  v-model="item.name" 
                  placeholder="请输入点检项目名称" 
                  class="item-name-input"
                />
                <el-input 
                  v-model="item.description" 
                  placeholder="请输入详细的点检操作说明或标准..." 
                  class="item-desc-input"
                />
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- 3. Bottom Action Buttons -->
    <footer class="action-footer">
      <el-button type="primary" class="confirm-btn" @click="submitForm">确认</el-button>
      <el-button class="back-btn" @click="goBack">返回</el-button>
    </footer>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const formRef = ref(null)

const formData = reactive({
  code: '',
  name: '',
  type: '',
  model: '',
  location: '',
  power: '',
  capacity: '',
  installTime: new Date(),
  topology: '',
  image: null
})

const imageUrl = ref('')
const inspectionItems = ref([])

const addInspectionItem = () => {
  inspectionItems.value.push({
    name: '',
    description: '',
    status: true
  })
}

const removeInspectionItem = (index) => {
  inspectionItems.value.splice(index, 1)
}

// Validation Rules
const validateCode = (rule, value, callback) => {
  if (!value) {
    return callback(new Error('请输入设备编号'))
  }
  const regex = /^[a-zA-Z0-9_-]+$/
  if (!regex.test(value)) {
    return callback(new Error('仅允许字母、数字、下划线、中划线'))
  }
  callback()
}

const validateLocation = (rule, value, callback) => {
  if (!value) {
    return callback(new Error('请输入安装位置'))
  }
  const regex = /^[\u4e00-\u9fa5]+$/
  if (!regex.test(value)) {
    return callback(new Error('仅允许输入中文'))
  }
  callback()
}

const validateNumber = (rule, value, callback) => {
  if (!value) {
    return callback(new Error('请输入数值'))
  }
  // Allow float with 2 decimal places, > 0
  const num = parseFloat(value)
  if (isNaN(num) || num <= 0) {
    return callback(new Error('数值需大于0'))
  }
  // Check decimal places strictly if needed, but simple float check is usually enough. 
  // User req: "保留2位小数" usually means display or input format. 
  // Let's ensure it's a valid number.
  if (!/^\d+(\.\d{1,2})?$/.test(value)) {
     return callback(new Error('请输入有效的数字（最多2位小数）'))
  }
  callback()
}

const rules = {
  code: [{ required: true, validator: validateCode, trigger: 'blur' }],
  name: [{ required: true, message: '请输入设备名称', trigger: 'blur' }],
  type: [{ required: true, message: '请选择设备类型', trigger: 'change' }],
  model: [{ required: true, message: '请选择设备型号', trigger: 'change' }],
  location: [{ required: true, validator: validateLocation, trigger: 'blur' }],
  power: [{ required: true, validator: validateNumber, trigger: 'blur' }],
  capacity: [{ required: true, validator: validateNumber, trigger: 'blur' }],
  installTime: [{ required: true, message: '请选择设备安装时间', trigger: 'change' }]
}

const handleImageChange = (file) => {
  imageUrl.value = URL.createObjectURL(file.raw)
  formData.image = file.raw
}

const submitForm = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate((valid, fields) => {
    if (valid) {
      console.log('Form Submitted:', formData)
      ElMessage.success('创建成功')
      router.back()
    } else {
      console.log('Validation Failed:', fields)
      ElMessage.error('请检查表单填写是否正确')
    }
  })
}

const goBack = () => {
  router.back()
}
</script>

<style scoped>
.device-create-page {
  background-color: white;
  height: 100%;
  display: flex;
  flex-direction: column;
  padding: 20px;
  box-sizing: border-box;
}

/* 1. Header */
.page-header {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
}

.back-icon {
  font-size: 20px;
  color: #165DFF; /* Blue Back Arrow */
}

.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

/* 2. Content Container */
.content-container {
  flex: 1;
  display: flex;
  gap: 40px; /* Increased gap for better separation */
  overflow: hidden; 
}

.left-panel {
  flex: 0 0 500px; /* Adjusted fixed width */
  overflow-y: auto;
  padding-right: 20px;
  border-right: 1px solid #E5E7EB;
}

.right-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow-y: hidden;
  padding-right: 20px; /* Add some padding on the right */
}

.panel-header {
  margin-bottom: 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 32px;
}

.panel-title {
  font-size: 16px;
  font-weight: 600;
  color: #111827;
  position: relative;
  padding-left: 12px;
}

.panel-title::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 4px;
  height: 16px;
  background-color: #165DFF;
  border-radius: 2px;
}

.inspection-list {
  flex: 1;
  overflow-y: auto;
  padding: 4px; /* Prevent shadow cut-off */
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 200px;
  color: #9CA3AF;
  font-size: 14px;
  background-color: #F9FAFB;
  border-radius: 8px;
  border: 1px dashed #E5E7EB;
}

.inspection-item-card {
  background-color: white;
  border: 1px solid #E5E7EB;
  border-radius: 8px;
  margin-bottom: 16px;
  transition: all 0.3s ease;
  overflow: hidden;
}

.inspection-item-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  border-color: #D1D5DB;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  background-color: #F9FAFB;
  border-bottom: 1px solid #E5E7EB;
}

.item-index {
  font-weight: 600;
  color: #374151;
  font-size: 14px;
}

.card-actions {
  display: flex;
  align-items: center;
  gap: 16px;
}

.card-body {
  padding: 20px;
}

.inline-form-row {
  display: flex;
  gap: 16px;
  align-items: center;
}

.item-name-input {
  flex: 3;
}

.item-desc-input {
  flex: 7;
}

/* Custom Input Styles override for the card content to fill width */
.inspection-item-card .el-textarea {
  width: 100%;
}

:deep(.inspection-item-card .el-textarea__inner) {
  padding: 8px;
  box-shadow: 0 0 0 1px #D1D5DB inset;
  border-radius: 4px;
}

:deep(.inspection-item-card .el-textarea__inner:focus) {
  box-shadow: 0 0 0 1px #165DFF inset;
}

.device-form {
  /* max-width removed, handled by panel width */
}

/* Form Item Label Style Override */
:deep(.el-form-item__label) {
  color: #111827;
  font-size: 14px;
}

/* Input Styles */
.custom-input, 
.custom-select {
  width: 300px;
}

:deep(.el-input__wrapper) {
  background-color: white;
  border-radius: 4px;
  box-shadow: 0 0 0 1px #D1D5DB inset; /* Gray Border */
  padding: 0 8px; /* Internal padding */
  height: 32px;
}

:deep(.el-input__wrapper.is-focus) {
  box-shadow: 0 0 0 1px #165DFF inset;
}

:deep(.el-input__inner) {
  height: 32px;
  font-size: 14px;
  color: #111827;
}

:deep(.el-input__inner::placeholder) {
  color: #9CA3AF;
}

/* Upload Style */
.image-uploader {
  width: 200px;
  height: 150px;
  border: 1px dashed #d9d9d9; /* Optional dashed border for upload area, user asked for gray background */
  border-radius: 4px;
  cursor: pointer;
  position: relative;
  overflow: hidden;
  background-color: #F3F4F6;
  display: flex;
  justify-content: center;
  align-items: center;
}

.image-uploader:hover {
  border-color: #165DFF;
}

.upload-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #9CA3AF;
  height: 100%;
  width: 100%;
}

.upload-icon {
  font-size: 24px;
  margin-bottom: 8px;
}

.upload-text {
  font-size: 12px;
}

.uploaded-image {
  width: 100%;
  height: 100%;
  display: block;
  object-fit: cover;
}

/* 3. Bottom Buttons */
.action-footer {
  margin-top: 20px;
  display: flex;
  gap: 20px;
  /* padding-left: 120px;  Removed to align center or left relative to whole page */
  justify-content: center;
  border-top: 1px solid #E5E7EB;
  padding-top: 20px;
}

.confirm-btn {
  background-color: #165DFF;
  border: none;
  width: 80px;
  height: 36px;
  border-radius: 4px;
  font-size: 14px;
}

.back-btn {
  background-color: #9CA3AF;
  border: none;
  color: white;
  width: 80px;
  height: 36px;
  border-radius: 4px;
  font-size: 14px;
}

.back-btn:hover {
  background-color: #8c939d;
  color: white;
}
</style>
