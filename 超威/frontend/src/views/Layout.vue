<template>
  <div class="app-layout">
    <!-- Header -->
    <header class="app-header">
      <div class="header-left">
        <div class="logo">超微云图</div>
      </div>
      <div class="header-right">
        <div class="project-info-display">
          <el-icon><OfficeBuilding /></el-icon>
          <span class="project-name-text">{{ currentProjectName }}</span>
          <el-button link type="primary" class="switch-btn" @click="handleSwitchProject">切换</el-button>
        </div>
        
        <el-dropdown @command="handleCommand">
          <div class="user-info">
            <el-avatar :size="24" icon="UserFilled" />
            <span class="username">用户名xxxx</span>
            <el-icon class="el-icon--right"><arrow-down /></el-icon>
          </div>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="changePassword">修改密码</el-dropdown-item>
              <el-dropdown-item command="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </header>

    <!-- Change Password Dialog -->
    <el-dialog
      v-model="passwordDialogVisible"
      title="修改密码"
      width="400px"
      append-to-body
    >
      <el-form :model="passwordForm" label-width="100px" ref="passwordFormRef">
        <el-form-item 
          label="原密码" 
          prop="oldPassword"
          :rules="[{ required: true, message: '请输入原密码', trigger: 'blur' }]"
        >
          <el-input 
            v-model="passwordForm.oldPassword" 
            type="password" 
            show-password 
            placeholder="请输入原密码"
          />
        </el-form-item>
        <el-form-item 
          label="新密码" 
          prop="newPassword"
          :rules="[{ required: true, message: '请输入新密码', trigger: 'blur' }]"
        >
          <el-input 
            v-model="passwordForm.newPassword" 
            type="password" 
            show-password 
            placeholder="请输入新密码"
          />
        </el-form-item>
        <el-form-item 
          label="确认新密码" 
          prop="confirmPassword"
          :rules="[
            { required: true, message: '请再次输入新密码', trigger: 'blur' },
            { validator: validateConfirmPassword, trigger: 'blur' }
          ]"
        >
          <el-input 
            v-model="passwordForm.confirmPassword" 
            type="password" 
            show-password 
            placeholder="请再次输入新密码"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="passwordDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="submitChangePassword">确定</el-button>
        </span>
      </template>
    </el-dialog>

    <div class="app-body">
      <!-- Sidebar -->
      <aside class="app-sidebar">
        <el-menu
          default-active="device-management"
          class="el-menu-vertical"
          background-color="#f5f7fa"
          text-color="#606266"
          active-text-color="#1890ff"
          router
          unique-opened
        >
          <el-sub-menu index="device">
            <template #title>
              <el-icon><Monitor /></el-icon>
              <span>设备管理</span>
            </template>
            <el-menu-item index="device-management">设备管理</el-menu-item>
            <el-menu-item index="device-overview">设备概览</el-menu-item>
            <el-menu-item index="history-data">历史数据</el-menu-item>
          </el-sub-menu>

          <el-sub-menu index="maintenance">
            <template #title>
              <el-icon><Tools /></el-icon>
              <span>维保管理</span>
            </template>
            <el-menu-item index="maintenance-order">维保工单</el-menu-item>
            <el-menu-item index="maintenance-plan">维保计划</el-menu-item>
          </el-sub-menu>

          <el-sub-menu index="alarm">
            <template #title>
              <el-icon><Bell /></el-icon>
              <span>告警管理</span>
            </template>
            <el-menu-item index="alarm-list">告警列表</el-menu-item>
            <el-menu-item index="alarm-settings">告警设置</el-menu-item>
          </el-sub-menu>

          <el-sub-menu index="system-settings">
            <template #title>
              <el-icon><Setting /></el-icon>
              <span>系统设置</span>
            </template>
            <el-menu-item index="project-list">项目管理</el-menu-item>
            <el-menu-item index="device-type">设备型号</el-menu-item>
            <el-menu-item index="indicator-type">指标类型</el-menu-item>
          </el-sub-menu>
          
           <el-sub-menu index="system-management">
            <template #title>
              <el-icon><Operation /></el-icon>
              <span>系统管理</span>
            </template>
            <el-menu-item index="user-manager">用户管理</el-menu-item>
            <el-menu-item index="role-manager">角色管理</el-menu-item>
            <el-menu-item index="operation-log">操作日志</el-menu-item>
          </el-sub-menu>
        </el-menu>
      </aside>

      <!-- Main Content -->
      <main class="app-main">
        <router-view v-slot="{ Component }">
          <keep-alive include="DeviceManager">
            <component :is="Component" />
          </keep-alive>
        </router-view>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { OfficeBuilding } from '@element-plus/icons-vue'

const router = useRouter()
const currentProjectName = ref('')
const passwordDialogVisible = ref(false)
const passwordFormRef = ref(null)
const passwordForm = ref({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})

const validateConfirmPassword = (rule, value, callback) => {
  if (value !== passwordForm.value.newPassword) {
    callback(new Error('两次输入密码不一致!'))
  } else {
    callback()
  }
}

onMounted(() => {
  currentProjectName.value = localStorage.getItem('currentProjectName') || '未选择项目'
})

const handleSwitchProject = () => {
  router.push('/portal')
}

const handleCommand = (command) => {
  if (command === 'logout') {
    // Clear session
    localStorage.removeItem('user')
    localStorage.removeItem('currentProjectId')
    localStorage.removeItem('currentProjectName')
    
    ElMessage.success('退出登录成功')
    router.push('/login')
  } else if (command === 'changePassword') {
    passwordForm.value = {
      oldPassword: '',
      newPassword: '',
      confirmPassword: ''
    }
    passwordDialogVisible.value = true
  }
}

const submitChangePassword = async () => {
  if (!passwordFormRef.value) return
  
  await passwordFormRef.value.validate((valid) => {
    if (valid) {
      // Call API to change password
      ElMessage.success('密码修改成功，请重新登录')
      passwordDialogVisible.value = false
      // Usually logout after password change
      handleCommand('logout')
    }
  })
}
</script>

<style scoped>
.app-layout {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.app-header {
  height: 50px;
  background-color: #0a1929;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  color: white;
}

.header-left .logo {
  font-size: 16px;
  font-weight: 500;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 20px;
}

.project-info-display {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(255,255,255,0.1);
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 14px;
}

.project-name-text {
  font-weight: 500;
}

.switch-btn {
  color: #409eff;
  font-size: 12px;
}

/* Customizing Element Plus Select in Header */
:deep(.el-input__wrapper) {
  background-color: white;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.username {
  font-size: 14px;
}

.app-body {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.app-sidebar {
  width: 200px;
  background-color: #f5f7fa;
  border-right: 1px solid #e6e6e6;
  overflow-y: auto;
}

.el-menu-vertical {
  border-right: none;
}

/* Sidebar Active State Customization */
:deep(.el-menu-item.is-active) {
  background-color: #e6f7ff;
  color: #1890ff;
  border-right: 2px solid #1890ff; /* Optional visual cue */
}

.app-main {
  flex: 1;
  background-color: #ffffff;
  padding: 16px;
  overflow-y: auto;
}
</style>
