<template>
  <div class="role-manager">
    <!-- Left: Role List -->
    <div class="left-panel">
      <div class="action-header">
        <el-button type="primary" class="add-role-btn" @click="handleAddRole">
          <el-icon><Plus /></el-icon> 新增角色
        </el-button>
      </div>
      
      <div class="role-list-wrapper">
        <div class="category-title">系统分类</div>
        <div class="role-list">
          <div
            v-for="role in roleList"
            :key="role.id"
            class="role-item"
            :class="{ active: currentRoleId === role.id }"
            @click="handleRoleSelect(role)"
          >
            <span class="role-name">{{ role.name }}</span>
            <span v-if="role.tag" class="role-tag">{{ role.tag }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Right: Permission Configuration -->
    <div class="right-panel">
      <div class="right-header">
        <div class="header-left">
          <div class="panel-title">角色权限</div>
          <div class="function-tab">模块功能</div>
        </div>
        <div class="header-actions">
          <el-button @click="handleReset">
            <el-icon><RefreshLeft /></el-icon> 重置
          </el-button>
          <el-button type="primary" @click="handleSave">
            <el-icon><Check /></el-icon> 保存
          </el-button>
        </div>
      </div>

      <div class="permission-container">
        <div v-for="module in permissionModules" :key="module.key" class="module-section">
          <div class="module-header">
            <el-checkbox
              v-model="module.checkAll"
              :indeterminate="module.isIndeterminate"
              @change="(val) => handleCheckAllChange(val, module)"
            >
              <span class="module-label">{{ module.label }}</span>
            </el-checkbox>
          </div>
          <div class="module-items">
            <el-checkbox-group v-model="checkedPermissions" @change="() => handleCheckedPermissionsChange(module)">
              <el-checkbox
                v-for="item in module.children"
                :key="item.key"
                :label="item.key"
                :value="item.key"
                class="permission-item"
              >
                {{ item.label }}
              </el-checkbox>
            </el-checkbox-group>
          </div>
        </div>
      </div>
    </div>

    <!-- Add Role Dialog (Mock) -->
    <el-dialog v-model="dialogVisible" title="新增角色" width="400px">
      <el-form>
        <el-form-item label="角色名称">
          <el-input placeholder="请输入角色名称" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="dialogVisible = false">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { Plus, RefreshLeft, Check } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

// --- Data ---
const roleList = ref([
  { id: 1, name: '超级管理员', permissions: ['all'] },
  { id: 2, name: '项目管理员', permissions: ['device-management', 'device-detail', 'maintenance-order', 'current-alarm'] },
  { id: 3, name: '项目用户', permissions: ['device-management', 'device-detail'] },
  { id: 4, name: '维护人员', permissions: ['maintenance-order', 'maintenance-plan'] }
])

const currentRoleId = ref(1)
const checkedPermissions = ref([])
const dialogVisible = ref(false)

// Permission Structure (Matching Menu Layout)
const permissionModules = reactive([
  {
    key: 'device',
    label: '设备管理',
    checkAll: false,
    isIndeterminate: false,
    children: [
      { key: 'device-management', label: '设备管理' },
      { key: 'device-detail', label: '设备详情' },
      { key: 'collection-point-settings', label: '采集点设置' },
      { key: 'history-data', label: '历史数据' },
      { key: 'device-ledger', label: '设备台账' }
    ]
  },
  {
    key: 'maintenance',
    label: '维保管理',
    checkAll: false,
    isIndeterminate: false,
    children: [
      { key: 'maintenance-order', label: '维保工单' },
      { key: 'maintenance-plan', label: '维保计划' }
    ]
  },
  {
    key: 'alarm',
    label: '告警管理',
    checkAll: false,
    isIndeterminate: false,
    children: [
      { key: 'current-alarm', label: '当前告警' },
      { key: 'history-alarm', label: '历史告警' },
      { key: 'alarm-rules', label: '告警规则' },
      { key: 'alarm-push', label: '告警推送' }
    ]
  },
  {
    key: 'system-settings',
    label: '系统设置',
    checkAll: false,
    isIndeterminate: false,
    children: [
      { key: 'project-list', label: '项目管理' },
      { key: 'device-type', label: '设备型号' },
      { key: 'indicator-type', label: '指标类型' }
    ]
  },
  {
    key: 'system-management',
    label: '系统管理',
    checkAll: false,
    isIndeterminate: false,
    children: [
      { key: 'user-manager', label: '用户管理' },
      { key: 'role-manager', label: '角色管理' },
      { key: 'operation-log', label: '操作日志查询' }
    ]
  }
])

// --- Methods ---

// Initialize state based on current selection
const updateModuleStates = () => {
  permissionModules.forEach(module => {
    const childKeys = module.children.map(c => c.key)
    // Find how many child keys are currently checked
    const checkedCount = childKeys.reduce((acc, key) => {
      return acc + (checkedPermissions.value.includes(key) ? 1 : 0)
    }, 0)

    module.checkAll = checkedCount === childKeys.length
    module.isIndeterminate = checkedCount > 0 && checkedCount < childKeys.length
  })
}

const handleRoleSelect = (role) => {
  currentRoleId.value = role.id
  // Simulate loading permissions
  if (role.permissions.includes('all')) {
    // Select all
    const allKeys = []
    permissionModules.forEach(m => m.children.forEach(c => allKeys.push(c.key)))
    checkedPermissions.value = allKeys
  } else {
    checkedPermissions.value = [...role.permissions]
  }
  updateModuleStates()
}

const handleCheckAllChange = (val, module) => {
  const childKeys = module.children.map(c => c.key)
  if (val) {
    // Add all children that aren't already checked
    childKeys.forEach(key => {
      if (!checkedPermissions.value.includes(key)) {
        checkedPermissions.value.push(key)
      }
    })
  } else {
    // Remove all children
    checkedPermissions.value = checkedPermissions.value.filter(key => !childKeys.includes(key))
  }
  module.isIndeterminate = false
}

const handleCheckedPermissionsChange = (module) => {
  const childKeys = module.children.map(c => c.key)
  const checkedCount = childKeys.reduce((acc, key) => {
    return acc + (checkedPermissions.value.includes(key) ? 1 : 0)
  }, 0)
  
  module.checkAll = checkedCount === childKeys.length
  module.isIndeterminate = checkedCount > 0 && checkedCount < childKeys.length
}

const handleAddRole = () => {
  dialogVisible.value = true
}

const handleReset = () => {
  const role = roleList.value.find(r => r.id === currentRoleId.value)
  if (role) {
    handleRoleSelect(role)
    ElMessage.info('已重置')
  }
}

const handleSave = () => {
  // Save logic here (mock)
  const role = roleList.value.find(r => r.id === currentRoleId.value)
  if (role) {
    // Update the mock data
    if (role.permissions.includes('all')) {
       // Super admin usually stays all, but for demo let's say we saved specific keys
       // But usually we don't edit super admin. Let's assume we can.
    }
    role.permissions = [...checkedPermissions.value]
    ElMessage.success('保存成功')
  }
}

// Init
onMounted(() => {
  handleRoleSelect(roleList.value[0])
})
</script>

<style scoped>
.role-manager {
  display: flex;
  height: 100%;
  background-color: #f0f2f5;
  gap: 16px;
  padding: 16px; /* Outer padding */
  box-sizing: border-box;
}

/* Left Panel */
.left-panel {
  width: 240px;
  background-color: white;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  border: 1px solid #e5e7eb;
}

.action-header {
  padding: 16px;
  border-bottom: 1px solid #f0f0f0;
}

.add-role-btn {
  width: 100%;
}

.role-list-wrapper {
  flex: 1;
  padding: 16px 0;
  overflow-y: auto;
}

.category-title {
  padding: 0 16px 8px;
  font-size: 12px;
  color: #999;
}

.role-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  cursor: pointer;
  transition: background-color 0.2s;
  font-size: 14px;
  color: #333;
}

.role-item:hover {
  background-color: #f5f7fa;
}

.role-item.active {
  background-color: #f2f3f5; /* Light gray selection */
  font-weight: 500;
}

.role-tag {
  background-color: #FAAD14; /* Yellow/Orange tag */
  color: white;
  font-size: 12px;
  padding: 0 6px;
  border-radius: 10px;
  height: 16px;
  line-height: 16px;
}

/* Right Panel */
.right-panel {
  flex: 1;
  background-color: white;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  border: 1px solid #e5e7eb;
}

.right-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  border-bottom: 1px solid #f0f0f0;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 24px;
}

.panel-title {
  font-size: 16px;
  font-weight: 600;
  color: #111827;
}

.function-tab {
  background-color: #e6f7ff;
  color: #165DFF;
  padding: 4px 12px;
  border-radius: 4px;
  font-size: 14px;
  font-weight: 500;
}

.header-actions {
  display: flex;
  gap: 12px;
}

/* Removed manual button styles */

/* Permission Content */
.permission-container {
  flex: 1;
  padding: 24px;
  overflow-y: auto;
}

.module-section {
  margin-bottom: 24px;
}

.module-header {
  background-color: #f9fafb;
  padding: 10px 16px;
  border: 1px solid #e5e7eb;
  border-bottom: none;
  border-radius: 4px 4px 0 0;
}

.module-label {
  font-weight: 600;
  color: #333;
}

.module-items {
  border: 1px solid #e5e7eb;
  border-top: none; /* Connect with header */
  border-radius: 0 0 4px 4px;
  padding: 16px;
  display: flex;
  flex-wrap: wrap;
  gap: 24px;
}

.permission-item {
  margin-right: 0 !important;
  width: 140px; /* Fixed width for grid alignment */
}
</style>