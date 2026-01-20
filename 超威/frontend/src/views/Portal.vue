<template>
  <div class="portal-container">
    <!-- Debug Info -->
    <div v-if="errorMsg" style="padding: 20px; background: #fee; color: red; text-align: center;">
      {{ errorMsg }}
    </div>

    <div class="portal-header">
      <div class="header-content">
        <div class="logo">
          <h1 class="title">超微云图</h1>
        </div>
        <div class="user-info">
          <span class="welcome-text">欢迎您，{{ userName }}</span>
          <el-button type="danger" plain size="small" @click="handleLogout">退出登录</el-button>
        </div>
      </div>
    </div>
    
    <div class="portal-content">
      <div class="content-wrapper">
        <div class="section-header">
          <h2 class="section-title">我的项目</h2>
          <p class="section-desc">请选择您要管理的项目以继续</p>
        </div>
        
        <!-- Search Area -->
        <div class="filter-area">
          <div class="filter-items">
            <div class="filter-item">
              <el-input 
                v-model="searchName"
                placeholder="请输入项目名称或代码" 
                class="custom-input" 
                style="width: 240px" 
                clearable
                :prefix-icon="Search"
              />
            </div>
            <div class="filter-item">
              <el-select 
                v-model="searchNature"
                placeholder="全部性质" 
                class="custom-select" 
                style="width: 160px"
                clearable
              >
                <el-option label="全部性质" value="" />
                <el-option label="国内" value="国内" />
                <el-option label="国外" value="国外" />
              </el-select>
            </div>
            <div class="filter-item">
              <el-select 
                v-model="searchStatus"
                placeholder="全部维保状态" 
                class="custom-select" 
                style="width: 160px"
                clearable
              >
                <el-option label="全部维保状态" value="" />
                <el-option label="质保期" value="质保期" />
                <el-option label="维保期" value="维保期" />
              </el-select>
            </div>
            <el-button class="refresh-btn" @click="handleReset">
              <el-icon><Refresh /></el-icon> 重置
            </el-button>
          </div>
        </div>
        
        <!-- Simplified rendering for debugging -->
        <div v-if="loading" style="padding: 20px; text-align: center;">
          加载中...
        </div>
        
        <div v-else-if="filteredProjects.length === 0" style="padding: 20px; text-align: center; color: #666;">
          暂无符合条件的项目
        </div>

        <div v-else class="project-grid">
          <div 
            v-for="project in filteredProjects" 
            :key="project.id" 
            class="project-card"
            @click="handleSelectProject(project)"
          >
            <div class="card-icon-wrapper">
              <!-- Use plain text fallback if icon fails -->
              <el-icon class="project-icon" :size="40"><OfficeBuilding /></el-icon>
            </div>
            <div class="card-body">
              <h3 class="project-name">{{ project.name }}</h3>
              <p class="project-code">{{ project.code }}</p>
              
              <div class="project-meta">
                <div class="meta-item">
                  <el-icon><Location /></el-icon>
                  <span class="meta-label">位置:</span>
                  <el-tooltip :content="project.location" placement="top" :show-after="500">
                    <span class="meta-value">{{ project.location || '-' }}</span>
                  </el-tooltip>
                </div>
                <div class="meta-item">
                  <el-icon><Files /></el-icon>
                  <span class="meta-label">性质:</span>
                  <span class="meta-value">{{ project.nature || '-' }}</span>
                </div>
                <div class="meta-item">
                  <el-icon><Timer /></el-icon>
                  <span class="meta-label">启用:</span>
                  <el-tooltip :content="project.startTime" placement="top" :show-after="500">
                    <span class="meta-value">{{ project.startTime || '-' }}</span>
                  </el-tooltip>
                </div>
                <div class="meta-item">
                  <el-icon><Setting /></el-icon>
                  <span class="meta-label">维保:</span>
                  <span class="meta-value">{{ project.maintenanceStatus || '-' }}</span>
                </div>
                <div class="meta-item">
                  <el-icon><UserFilled /></el-icon>
                  <span class="meta-label">负责人:</span>
                  <span class="meta-value">{{ project.manager || '-' }}</span>
                </div>
              </div>
              
              <div class="card-footer">
                <span 
                  class="status-badge" 
                  :class="project.status === '正常' ? 'status-normal' : 'status-warning'"
                >
                  {{ project.status || '未知' }}
                </span>
                <el-icon class="arrow-icon"><ArrowRight /></el-icon>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onErrorCaptured, computed } from 'vue'
import { useRouter } from 'vue-router'
import { OfficeBuilding, Location, ArrowRight, Timer, Files, UserFilled, Setting, Search, Refresh } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const router = useRouter()
const loading = ref(true) // Start with loading true
const projects = ref([])
const userName = ref('管理员')
const errorMsg = ref('')

// Search state
const searchName = ref('')
const searchNature = ref('')
const searchStatus = ref('')

// Filtered projects
const filteredProjects = computed(() => {
  return projects.value.filter(p => {
    // Fuzzy search for name or code
    const nameMatch = !searchName.value || 
      p.name.toLowerCase().includes(searchName.value.toLowerCase()) || 
      p.code.toLowerCase().includes(searchName.value.toLowerCase())
    
    // Exact match for nature
    const natureMatch = !searchNature.value || p.nature === searchNature.value
    
    // Exact match for maintenance status
    const statusMatch = !searchStatus.value || p.maintenanceStatus === searchStatus.value
    
    return nameMatch && natureMatch && statusMatch
  })
})

const handleReset = () => {
  searchName.value = ''
  searchNature.value = ''
  searchStatus.value = ''
}

// Catch component errors
onErrorCaptured((err) => {
  console.error('Portal Error:', err)
  errorMsg.value = '页面渲染错误: ' + err.message
  return false
})

onMounted(async () => {
  try {
    // Check login
    const storedUser = localStorage.getItem('user')
    if (storedUser) {
      try {
        const userObj = JSON.parse(storedUser)
        userName.value = userObj.userName || userObj.loginName || '用户'
      } catch (e) {
        console.error('User parse error', e)
      }
    }
    
    // Force mock data immediately
    useMockData()
    loading.value = false
    
    // Try fetch in background
    // fetchProjects()
  } catch (err) {
    console.error('Mounted Error:', err)
    errorMsg.value = '初始化错误: ' + err.message
    loading.value = false
  }
})

const useMockData = () => {
  projects.value = [
    { 
      id: 1, 
      name: '厦门软三项目', 
      code: 'FJ-DC-001', 
      location: '中国 / 福建', 
      startTime: '2020-10-10',
      nature: '国内',
      maintenanceStatus: '质保期',
      manager: 'XXX',
      status: '正常' 
    },
    { 
      id: 2, 
      name: '北京亦庄数据中心', 
      code: 'BJ-YZ-002', 
      location: '中国 / 北京', 
      startTime: '2021-05-15',
      nature: '国内',
      maintenanceStatus: '维保期',
      manager: '王XX',
      status: '正常' 
    }
  ]
}


// Keep the fetch logic but don't block rendering
const fetchProjects = async () => {
  try {
    const controller = new AbortController()
    const timeoutId = setTimeout(() => controller.abort(), 2000)
    
    const response = await fetch('http://localhost:8080/api/projects', {
      signal: controller.signal
    })
    clearTimeout(timeoutId)
    
    if (response.ok) {
      const data = await response.json()
      if (data && data.length > 0) {
        projects.value = data
      }
    }
  } catch (error) {
    console.warn('Backend fetch failed, keeping mock data', error)
  }
}

const handleSelectProject = (project) => {
  localStorage.setItem('currentProjectId', project.id)
  localStorage.setItem('currentProjectName', project.name)
  ElMessage.success(`已进入项目：${project.name}`)
  router.push('/')
}

const handleLogout = () => {
  localStorage.removeItem('user')
  localStorage.removeItem('currentProjectId')
  localStorage.removeItem('currentProjectName')
  router.push('/login')
}
</script>

<style scoped>
.portal-container {
  min-height: 100vh;
  background-color: #f0f2f5;
  display: flex;
  flex-direction: column;
}

.portal-header {
  background-color: #fff;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
  padding: 0 40px;
  height: 64px;
  display: flex;
  align-items: center;
  position: sticky;
  top: 0;
  z-index: 10;
}

.header-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.title {
  margin: 0;
  font-size: 20px;
  color: #165DFF;
  font-weight: 600;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 16px;
}

.welcome-text {
  color: #666;
  font-size: 14px;
}

.portal-content {
  flex: 1;
  padding: 40px 20px;
  display: flex;
  justify-content: center;
}

.content-wrapper {
  width: 100%;
  max-width: 1200px;
}

.section-header {
  margin-bottom: 32px;
}

.section-title {
  font-size: 24px;
  color: #1d2129;
  margin: 0 0 8px 0;
}

.section-desc {
  color: #86909c;
  font-size: 14px;
  margin: 0;
}

.project-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 24px;
}

.project-card {
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
  transition: all 0.3s ease;
  cursor: pointer;
  border: 1px solid #e5e6eb;
  position: relative;
  display: flex;
  flex-direction: column;
}

.project-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 10px 20px rgba(0,0,0,0.1);
  border-color: #165DFF;
}

.card-icon-wrapper {
  height: 100px;
  background: linear-gradient(135deg, #e8f3ff 0%, #f7f8fa 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #165DFF;
}

.card-body {
  padding: 20px;
  flex: 1;
  display: flex;
  flex-direction: column;
}

.project-name {
  margin: 0 0 4px 0;
  font-size: 16px;
  font-weight: 600;
  color: #1d2129;
  line-height: 1.5;
}

.project-code {
  color: #86909c;
  font-size: 12px;
  margin: 0 0 16px 0;
}

.project-meta {
  margin-bottom: 20px;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 10px; /* Increased gap */
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #4e5969;
  font-size: 13px;
  overflow: hidden;
}

.meta-label {
  color: #86909c;
  white-space: nowrap;
  min-width: 40px; /* Align labels slightly */
}

.meta-value {
  color: #1d2129;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  flex: 1;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 16px;
  border-top: 1px solid #f2f3f5;
}

.status-badge {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.status-normal {
  background-color: #e8ffea;
  color: #00b42a;
}

.status-warning {
  background-color: #fff7e8;
  color: #ff7d00;
}

.arrow-icon {
  color: #c9cdd4;
  transition: transform 0.3s;
}

/* Filter Area Styles */
.filter-area {
  background: #fff;
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}

.filter-items {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  align-items: center;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.refresh-btn {
  margin-left: 8px;
}

/* Custom Input Styles */
:deep(.custom-input .el-input__wrapper) {
  box-shadow: 0 0 0 1px #e5e6eb inset;
  border-radius: 4px;
}

:deep(.custom-input .el-input__wrapper:hover) {
  box-shadow: 0 0 0 1px #165DFF inset;
}

:deep(.custom-input .el-input__wrapper.is-focus) {
  box-shadow: 0 0 0 1px #165DFF inset !important;
}

/* Custom Select Styles */
:deep(.custom-select .el-select__wrapper) {
  box-shadow: 0 0 0 1px #e5e6eb inset;
  border-radius: 4px;
}

:deep(.custom-select .el-select__wrapper:hover) {
  box-shadow: 0 0 0 1px #165DFF inset;
}

:deep(.custom-select .el-select__wrapper.is-focused) {
  box-shadow: 0 0 0 1px #165DFF inset !important;
}

.project-card:hover .arrow-icon {
  color: #165DFF;
  transform: translateX(4px);
}
</style>
