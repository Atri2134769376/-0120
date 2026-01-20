<template>
  <div class="system-settings">
    <div class="page-header">
      <h1 class="page-title">参数设置</h1>
    </div>

    <div class="settings-container">
      <div class="section-title">基础设置</div>
      
      <el-form :model="form" label-width="120px" class="settings-form">
        <el-form-item label="系统名称">
          <el-input v-model="form.systemName" placeholder="请输入系统名称" class="custom-input" />
        </el-form-item>
        
        <el-form-item label="系统 Logo">
          <el-upload
            class="image-uploader"
            action="#"
            :show-file-list="false"
            :auto-upload="false"
            :on-change="handleLogoChange"
          >
            <img v-if="form.systemLogo" :src="form.systemLogo" class="uploaded-image" />
            <div v-else class="upload-placeholder">
              <el-icon class="upload-icon"><Plus /></el-icon>
              <div class="upload-text">上传图标</div>
            </div>
          </el-upload>
          <div class="form-tip">建议尺寸 200x200，支持 JPG/PNG 格式，文件小于 2MB</div>
        </el-form-item>

        <el-form-item>
          <el-button type="primary" class="save-btn" @click="handleSave">
            <el-icon><Check /></el-icon> 保存配置
          </el-button>
          <el-button class="reset-btn" @click="handleReset">
            <el-icon><RefreshLeft /></el-icon> 重置
          </el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus, Check, RefreshLeft } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { useSystemStore } from '../store/system'

const systemStore = useSystemStore()

const form = ref({
  systemName: '',
  systemLogo: ''
})

onMounted(() => {
  // Init form with store data
  form.value.systemName = systemStore.systemName
  form.value.systemLogo = systemStore.systemLogo
})

const handleLogoChange = (uploadFile) => {
  const file = uploadFile.raw
  const isImage = file.type === 'image/jpeg' || file.type === 'image/png'
  const isLt2M = file.size / 1024 / 1024 < 2

  if (!isImage) {
    ElMessage.error('上传头像图片只能是 JPG/PNG 格式!')
    return
  }
  if (!isLt2M) {
    ElMessage.error('上传头像图片大小不能超过 2MB!')
    return
  }

  // Convert to Base64 for simple local storage
  const reader = new FileReader()
  reader.readAsDataURL(file)
  reader.onload = () => {
    form.value.systemLogo = reader.result
  }
}

const handleSave = () => {
  if (!form.value.systemName) {
    ElMessage.warning('请输入系统名称')
    return
  }
  
  systemStore.setSystemName(form.value.systemName)
  systemStore.setSystemLogo(form.value.systemLogo)
  ElMessage.success('配置已保存')
}

const handleReset = () => {
  form.value.systemName = '超微云图'
  form.value.systemLogo = ''
}
</script>

<style scoped>
.system-settings {
  padding: 20px;
  background-color: #fff;
  min-height: 100vh;
}

.page-header {
  margin-bottom: 20px;
}

.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
  margin: 0;
}

.settings-container {
  max-width: 800px;
}

.section-title {
  font-size: 14px;
  font-weight: bold;
  color: #111827;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid #E5E7EB;
}

.settings-form {
  padding: 10px 0;
}

.custom-input {
  width: 300px;
}

.form-tip {
  font-size: 12px;
  color: #909399;
  margin-top: 8px;
  line-height: 1.5;
}

/* Button Styles */
.save-btn {
  /* Removed manual color */
  border-radius: 4px;
  padding: 8px 20px;
}

.reset-btn {
  border-radius: 4px;
  padding: 8px 20px;
  margin-left: 10px;
}

/* Upload Styles */
.image-uploader {
  width: 200px;
  height: 150px;
  border: 1px dashed #d9d9d9;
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
  object-fit: contain; /* Kept contain for logo */
}
</style>