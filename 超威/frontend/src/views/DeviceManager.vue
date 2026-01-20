<!--
  DeviceManager.vue
  设备管理主页面
  
  Business Logic:
  1. 展示所有设备的基础信息列表（编号、名称、类型、型号、位置等）。
  2. 提供多维度筛选查询（名称、状态、类型、型号）。
  3. 设备状态监控：实时展示在线/离线状态，以及当前告警概况。
  4. 操作入口：新建设备、批量导入/导出、单设备配置、编辑、删除。
-->
<template>
  <div class="device-manager">
    <!-- Page Title -->
    <div class="page-title">设备管理</div>

    <!-- Query Form -->
    <div class="query-area">
      <div class="query-controls">
        <div class="query-item">
          <span class="label">设备名称</span>
          <el-input v-model="queryParams.name" placeholder="请输入设备名称..." style="width: 160px;" />
        </div>
        <div class="query-item">
          <span class="label">设备状态</span>
          <el-select v-model="queryParams.status" placeholder="全部状态" style="width: 120px;">
            <el-option label="全部状态" value="" />
            <el-option label="在线" value="online" />
            <el-option label="离线" value="offline" />
          </el-select>
        </div>
        <div class="query-item">
          <span class="label">设备类型</span>
          <el-select v-model="queryParams.type" placeholder="全部状态" style="width: 120px;">
             <el-option label="全部状态" value="" />
             <el-option label="风机" value="fan" />
          </el-select>
        </div>
        <div class="query-item">
          <span class="label">设备型号</span>
          <el-select v-model="queryParams.model" placeholder="全部状态" style="width: 120px;">
             <el-option label="全部状态" value="" />
          </el-select>
        </div>
      </div>
      
      <div class="query-actions">
        <el-button class="refresh-btn" circle>
          <el-icon><Refresh /></el-icon>
        </el-button>
        
        <el-button type="primary" @click="handleSearch">
          查询
        </el-button>
      </div>
    </div>

    <!-- Action Buttons -->
    <div class="action-area">
      <div class="left-actions">
        <el-button class="action-btn">
          <el-icon><Upload /></el-icon> 批量导入
        </el-button>
        <el-button class="action-btn">
          <el-icon><Download /></el-icon> 批量导出(4)
        </el-button>
      </div>
      <!-- Prototype markers (4, 1) ignored as they are design notes, but implemented if needed -->
      <div class="right-actions">
        <el-button type="primary" @click="goToCreate">
          <el-icon><Plus /></el-icon> 新建设备
        </el-button>
      </div>
    </div>

    <!-- Device Table -->
    <div class="table-wrapper">
      <el-table
        :data="tableData"
        style="width: 100%;"
        height="100%"
        :header-cell-style="{ background: '#fafafa', color: '#595959', height: '40px' }"
        :row-style="{ height: '48px' }"
      >
        <el-table-column type="selection" width="50" />
        <el-table-column label="设备编号" width="120" align="center">
          <template #default="scope">
            <span class="link-text" @click="goToDetail(scope.row)">{{ scope.row.code }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="name" label="设备名称" width="150" />
        <el-table-column prop="type" label="设备类型" width="100" />
        <el-table-column prop="model" label="设备型号" width="150" />
        <el-table-column label="当前告警" width="180">
          <template #default="scope">
            <span v-if="scope.row.alarm" class="alarm-text">{{ scope.row.alarm }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="location" label="安装位置" width="180" />
        <el-table-column prop="power" label="功率(kW·h)" width="100" />
        <el-table-column prop="flow" label="流量(m³/h)" width="100" />
        <el-table-column label="设备状态" width="100" align="center">
          <template #default="scope">
            <div class="status-tag" :class="scope.row.status === '在线' ? 'status-online' : (scope.row.status === '离线' ? 'status-offline' : 'status-unknown')">
              {{ scope.row.status }}
            </div>
          </template>
        </el-table-column>
        <el-table-column label="操作" min-width="300" align="center">
          <template #default="scope">
            <div class="action-cell">
              <el-button 
                type="primary" 
                class="action-btn-base action-btn-edit" 
                :disabled="!scope.row.canEdit"
              >
                修改
              </el-button>
              <el-button 
                type="primary" 
                class="action-btn-base action-btn-setting" 
                :disabled="!scope.row.canEdit" 
                @click="goToConfig(scope.row)"
              >
                设置
              </el-button>
              <el-button 
                type="danger" 
                class="action-btn-base action-btn-delete" 
                :disabled="!scope.row.canDelete"
              >
                删除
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
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

/**
 * 查询参数模型
 * @property {string} name - 设备名称模糊搜索
 * @property {string} status - 设备在线状态 (online/offline)
 * @property {string} type - 设备大类 (如：风机、泵机)
 * @property {string} model - 具体设备型号
 */
const queryParams = ref({
  name: '',
  status: '',
  type: '',
  model: ''
})

/**
 * 执行查询操作
 * 业务逻辑：根据 queryParams 过滤列表数据，通常需要重置分页到第一页
 */
const handleSearch = () => {
  console.log('Searching...', queryParams.value)
}

const goToDetail = (row) => {
  router.push({ name: 'DeviceDetail', query: { id: row.code } })
}

const goToCreate = () => {
  router.push({ name: 'DeviceCreate' })
}

// Pagination
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(100)

const handleSizeChange = (val) => {
  console.log(`${val} items per page`)
}

const handleCurrentChange = (val) => {
  console.log(`current page: ${val}`)
}

// Mock Data (10 records)
/**
 * 设备列表数据
 * 
 * 字段说明：
 * - code: 设备唯一编号，点击可跳转详情
 * - alarm: 告警概况字符串，业务要求显示 "警告(N)·严重(M)" 格式，高亮显示
 * - status: 设备状态，决定列表行的状态标签颜色 (online=绿色, offline=灰色, unknown=浅灰)
 * - canEdit/canDelete: 权限控制标志，控制操作列按钮的禁用状态
 */
const tableData = ref([
  {
    code: 'DC-001',
    name: '1#风机设备',
    type: '风机',
    model: 'ZETA-000001',
    alarm: '警告(6)·严重(2)',
    location: 'XXX智慧工厂',
    power: '45.5',
    flow: '120',
    status: '在线',
    canEdit: true,
    canDelete: true
  },
  {
    code: 'DC-002',
    name: '2#压缩机',
    type: '压缩机',
    model: 'ZETA-000002',
    alarm: '',
    location: 'XXX智慧工厂',
    power: '78.3',
    flow: '200',
    status: '离线',
    canEdit: true,
    canDelete: true
  },
  {
    code: 'DC-003',
    name: '3#泵站',
    type: '泵机',
    model: 'ZETA-000003',
    alarm: '',
    location: 'XXX智慧工厂',
    power: '44.3',
    flow: '130',
    status: '未知', // Using "Unknown" to simulate the gray/disabled state in description
    canEdit: false,
    canDelete: false
  },
  {
    code: 'DC-004',
    name: '4#冷却塔',
    type: '冷却塔',
    model: 'CT-2023X',
    alarm: '警告(1)',
    location: 'XXX智慧工厂',
    power: '12.5',
    flow: '80',
    status: '在线',
    canEdit: true,
    canDelete: true
  },
  {
    code: 'DC-005',
    name: '5#发电机',
    type: '发电机',
    model: 'GEN-500',
    alarm: '',
    location: '备用电源间',
    power: '0.0',
    flow: '0',
    status: '离线',
    canEdit: true,
    canDelete: true
  },
  {
    code: 'DC-006',
    name: '6#空调机组',
    type: '空调',
    model: 'AC-100',
    alarm: '',
    location: '办公楼顶层',
    power: '22.1',
    flow: '500',
    status: '在线',
    canEdit: true,
    canDelete: true
  },
  {
    code: 'DC-007',
    name: '7#排污泵',
    type: '泵机',
    model: 'PUMP-X1',
    alarm: '严重(1)',
    location: '污水处理站',
    power: '15.0',
    flow: '50',
    status: '在线',
    canEdit: true,
    canDelete: true
  },
  {
    code: 'DC-008',
    name: '8#传送带电机',
    type: '电机',
    model: 'M-200',
    alarm: '',
    location: '流水线A',
    power: '5.5',
    flow: '0',
    status: '在线',
    canEdit: true,
    canDelete: true
  },
  {
    code: 'DC-009',
    name: '9#锅炉',
    type: '锅炉',
    model: 'BL-800',
    alarm: '',
    location: '动力车间',
    power: '100.2',
    flow: '50',
    status: '离线',
    canEdit: true,
    canDelete: true
  },
  {
    code: 'DC-010',
    name: '10#监控主机',
    type: '服务器',
    model: 'SRV-PRO',
    alarm: '',
    location: '中控室',
    power: '0.8',
    flow: '0',
    status: '在线',
    canEdit: true,
    canDelete: true
  }
])
</script>

<style scoped>
* {
  box-sizing: border-box;
}

.device-manager {
  height: 100%;
  background-color: #fff;
  padding: 20px;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
  flex-shrink: 0;
}

.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 16px;
  flex-shrink: 0;
}

.query-area {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  flex-shrink: 0;
}

.query-controls {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 16px;
}

.query-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.query-item .label {
  font-size: 14px;
  color: #606266;
  white-space: nowrap;
}

.action-area {
  margin: 16px 0;
  display: flex;
  justify-content: space-between;
  flex-shrink: 0;
}

.table-wrapper {
  flex: 1;
  min-height: 0; /* Crucial for nested flex scrolling */
  border: 1px solid #e8e8e8;
  border-radius: 4px;
  overflow: hidden;
}

/* Table Styles */
.link-text {
  color: #1890ff;
  cursor: pointer;
}

.alarm-text {
  color: #1890ff; /* Per description: Blue text for alarms */
}

.status-tag {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 2px;
  color: white;
  font-size: 12px;
  text-align: center;
  min-width: 40px;
}

.status-online {
  background-color: #52c41a; /* Green */
}

.status-offline {
  background-color: #8c8c8c; /* Gray */
}

.status-unknown {
  background-color: #d9d9d9; /* Lighter Gray */
  color: #999;
}

.action-cell {
  display: flex;
  justify-content: center;
  gap: 8px;
  white-space: nowrap;
}

.action-btn-base {
  border-radius: 4px;
  padding: 4px 12px;
  height: 28px;
  font-size: 12px;
  border: none;
  color: white;
}

.action-btn-base:disabled {
  background-color: #a0cfff;
  border-color: #a0cfff;
  opacity: 0.6;
}

.action-btn-edit {
  background-color: #165DFF;
}

.action-btn-setting {
  background-color: #FF7D00; /* Orange for Setting to distinguish */
}

.action-btn-delete {
  background-color: #F53F3F;
}
</style>
