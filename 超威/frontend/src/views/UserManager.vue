<template>
  <div class="user-manager">
    <!-- Page Title -->
    <div class="page-header">
      <h1 class="page-title">用户管理</h1>
    </div>

    <!-- Filter Area -->
    <div class="filter-area">
      <div class="filter-controls">
        <div class="filter-item">
          <span class="label">用户名称</span>
          <el-input 
            v-model="searchName" 
            placeholder="用户名称" 
            style="width: 200px" 
            clearable
          />
        </div>
        <div class="filter-item">
          <span class="label">用户角色</span>
          <el-select 
            v-model="searchRole" 
            placeholder="用户角色" 
            style="width: 150px" 
            clearable
          >
            <el-option label="系统管理员" value="系统管理员" />
            <el-option label="项目管理员" value="项目管理员" />
            <el-option label="项目方用户" value="项目方用户" />
            <el-option label="维护人员" value="维护人员" />
          </el-select>
        </div>
      </div>
      <div class="filter-actions">
        <el-button class="refresh-btn" circle @click="handleReset">
          <el-icon><Refresh /></el-icon>
        </el-button>
        <el-button type="primary" class="search-btn" @click="handleSearch">查询</el-button>
      </div>
    </div>

    <!-- Action Area -->
    <div class="action-area">
      <el-button type="primary" class="new-btn" @click="handleAdd">
        <el-icon><Plus /></el-icon> 新增用户
      </el-button>
    </div>

    <!-- User Table -->
    <div class="table-section">
      <el-table
        :data="pagedData"
        style="width: 100%"
        :header-cell-style="{ background: '#F3F4F6', color: '#6B7280', height: '40px', fontSize: '14px' }"
        :row-style="{ height: '48px', color: '#111827' }"
      >
        <el-table-column type="selection" width="40" align="center" />
        <el-table-column prop="userName" label="用户名称" min-width="120" align="center" />
        <el-table-column prop="role" label="用户角色" min-width="120" align="center" />
        <el-table-column prop="regTime" label="注册时间" min-width="180" align="center" />
        <el-table-column prop="email" label="邮箱" min-width="200" align="center" />
        <el-table-column prop="mobile" label="手机" min-width="150" align="center" />
        <el-table-column label="状态" min-width="150" align="center">
          <template #default="scope">
            <div class="status-container">
               <el-switch
                v-model="scope.row.status"
                :active-value="1"
                :inactive-value="0"
                style="--el-switch-on-color: #165DFF; --el-switch-off-color: #D1D5DB"
              />
              <span class="status-text">{{ scope.row.status === 1 ? '已启用' : '已禁用' }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="操作" min-width="260" align="center">
          <template #default="scope">
            <div class="action-buttons">
              <el-button type="primary" class="custom-action-btn" @click="handleEdit(scope.row)">
                <el-icon style="margin-right: 4px"><EditPen /></el-icon> 编辑
              </el-button>
              <el-button type="warning" class="custom-action-btn" @click="handleResetPassword(scope.row)">
                <el-icon style="margin-right: 4px"><Key /></el-icon> 重置密码
              </el-button>
              <el-button 
                v-if="scope.row.canDelete" 
                type="danger" 
                class="custom-action-btn" 
                @click="handleDelete(scope.row)"
              >
                <el-icon style="margin-right: 4px"><Delete /></el-icon> 删除
              </el-button>
            </div>
          </template>
        </el-table-column>
      </el-table>
    </div>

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

    <!-- User Dialog -->
    <el-dialog
      v-model="dialogVisible"
      :title="dialogType === 'add' ? '新增用户' : '编辑用户'"
      width="500px"
    >
      <el-form :model="form" label-width="80px">
        <el-form-item label="用户名称">
          <el-input v-model="form.userName" placeholder="请输入" />
        </el-form-item>
        <el-form-item 
          label="登录密码" 
          v-if="dialogType === 'add'"
          required
        >
          <el-input v-model="form.password" type="password" placeholder="请输入密码" show-password />
        </el-form-item>
        <el-form-item label="用户角色">
          <el-select v-model="form.role" placeholder="请选择">
            <el-option label="系统管理员" value="系统管理员" />
            <el-option label="项目管理员" value="项目管理员" />
            <el-option label="项目方用户" value="项目方用户" />
            <el-option label="维护人员" value="维护人员" />
          </el-select>
        </el-form-item>
        <el-form-item label="电子邮箱">
          <el-input v-model="form.email" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="手机">
          <el-input v-model="form.mobile" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="状态">
          <el-switch
            v-model="form.status"
            :active-value="1"
            :inactive-value="0"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit">确定</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- Reset Password Dialog -->
    <el-dialog
      v-model="resetPasswordVisible"
      title="重置密码"
      width="400px"
    >
      <el-form :model="resetPasswordForm" label-width="80px">
        <el-form-item label="新密码" required>
          <el-input 
            v-model="resetPasswordForm.newPassword" 
            type="password" 
            placeholder="请输入新密码" 
            show-password
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="resetPasswordVisible = false">取消</el-button>
          <el-button type="primary" @click="submitResetPassword">确定</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus, EditPen, Delete, Search, Refresh, Key } from '@element-plus/icons-vue'

const dialogVisible = ref(false)
const resetPasswordVisible = ref(false)
const dialogType = ref('add') // 'add' or 'edit'
const searchName = ref('')
const searchRole = ref('')

const form = ref({
  id: null,
  userName: '',
  role: '',
  email: '',
  mobile: '',
  status: 1,
  password: ''
})

const resetPasswordForm = ref({
  id: null,
  newPassword: ''
})

const handleSearch = () => {
  currentPage.value = 1
  ElMessage.success('查询成功')
}

const handleReset = () => {
  searchName.value = ''
  searchRole.value = ''
  currentPage.value = 1
  ElMessage.success('重置成功')
}

const filteredTableData = computed(() => {
  return tableData.value.filter(item => {
    const matchName = !searchName.value || item.userName.includes(searchName.value)
    const matchRole = !searchRole.value || item.role === searchRole.value
    return matchName && matchRole
  })
})

// Pagination
const currentPage = ref(1)
const pageSize = ref(10)

const total = computed(() => filteredTableData.value.length)

const pagedData = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return filteredTableData.value.slice(start, end)
})

const handleAdd = () => {
  dialogType.value = 'add'
  form.value = {
    id: null,
    userName: '',
    role: '',
    email: '',
    mobile: '',
    status: 1,
    password: ''
  }
  dialogVisible.value = true
}

const handleEdit = (row) => {
  dialogType.value = 'edit'
  form.value = { ...row, password: '' } // Don't show password in edit
  dialogVisible.value = true
}

const handleResetPassword = (row) => {
  resetPasswordForm.value = {
    id: row.id,
    newPassword: ''
  }
  resetPasswordVisible.value = true
}

const submitResetPassword = () => {
  if (!resetPasswordForm.value.newPassword) {
    ElMessage.warning('请输入新密码')
    return
  }
  // Here you would call API to reset password
  ElMessage.success('密码重置成功')
  resetPasswordVisible.value = false
}

const handleDelete = (row) => {
  ElMessageBox.confirm('确认删除该用户吗?', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    tableData.value = tableData.value.filter(item => item.id !== row.id)
    ElMessage.success('删除成功')
  })
}

const handleSubmit = () => {
  if (dialogType.value === 'add') {
    const newUser = { 
      ...form.value, 
      id: Date.now(), 
      regTime: new Date().toLocaleString(),
      canDelete: true 
    }
    tableData.value.push(newUser)
    ElMessage.success('添加成功')
  } else {
    const index = tableData.value.findIndex(item => item.id === form.value.id)
    if (index !== -1) {
      tableData.value[index] = { ...tableData.value[index], ...form.value }
      ElMessage.success('修改成功')
    }
  }
  dialogVisible.value = false
}

const handleSizeChange = (val) => {
  pageSize.value = val
  currentPage.value = 1
}

const handleCurrentChange = (val) => {
  currentPage.value = val
}

// Mock Data
const tableData = ref([
  {
    id: 1,
    userName: '陈 XX',
    role: '系统管理员',
    regTime: '2025-11-19 10:25:30',
    email: 'xxxxxxx@xxxx.com',
    mobile: '',
    status: 1,
    canDelete: false
  },
  {
    id: 2,
    userName: '许 XX',
    role: '项目管理员',
    regTime: '2025-11-19 10:25:30',
    email: 'xxxxxxx@xxxx.com',
    mobile: '',
    status: 1,
    canDelete: true
  },
  {
    id: 3,
    userName: '',
    role: '项目方用户',
    regTime: '2025-11-19 10:25:30',
    email: 'xxxxxxx@xxxx.com',
    mobile: '',
    status: 1,
    canDelete: true
  },
  {
    id: 4,
    userName: '',
    role: '维护人员',
    regTime: '2025-11-19 10:25:30',
    email: 'xxxxxxx@xxxx.com',
    mobile: '',
    status: 0,
    canDelete: true
  }
])
</script>

<style scoped>
.user-manager {
  background-color: white;
  min-height: 100%;
}

.page-header {
  margin-bottom: 15px;
}

.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
  margin: 0;
  text-align: left;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

.filter-area {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
  border: 1px solid #E5E7EB;
  padding: 15px;
  background-color: white;
}

.table-section {
  border: 1px solid #E5E7EB;
  padding: 8px;
  border-radius: 4px;
  background-color: white;
}

.filter-controls {
  display: flex;
  gap: 24px;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.label {
  font-size: 14px;
  color: #606266;
  white-space: nowrap;
}

.filter-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}

.refresh-btn {
  width: 32px;
  height: 32px;
  padding: 0;
  border: 1px solid #dcdfe6;
}

.action-area {
  margin-bottom: 15px;
  display: flex;
  justify-content: flex-end;
}

.new-btn {
  background-color: #165DFF;
  border-radius: 4px;
  border: none;
  font-size: 14px;
}

.status-container {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.status-text {
  font-size: 14px;
  color: #000;
}

.action-buttons {
  display: flex;
  justify-content: center;
  gap: 8px;
}

.custom-action-btn {
  height: 28px;
  border-radius: 4px;
  padding: 0 12px;
  font-size: 12px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  /* Colors are handled by type="..." prop */
}
</style>
