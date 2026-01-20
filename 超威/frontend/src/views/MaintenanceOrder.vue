<template>
  <!--
    维保工单 (MaintenanceOrder)
    业务功能：
    1. 工单查询: 支持按工单状态（待执行/已通过/待审核）、负责人及执行时间进行筛选。
    2. 工单列表: 展示维保工单的详细信息，包括维保设备、负责人、联系方式及执行结果。
    3. 工单处理: 根据工单状态流转进行不同操作（待处理->处理，待审核->审核，已完成->查看）。
    4. 状态流转: 管理工单的全生命周期，从创建、分配、执行到审核归档。
  -->
  <div class="maintenance-order">
    <!-- 1. Top Title -->
    <div class="page-title">维保工单</div>

    <!-- 2. Filter & Query Area -->
    <div class="filter-area">
      <div class="filter-controls">
        <div class="filter-item">
          <span class="label">工单状态</span>
          <el-select v-model="queryParams.status" placeholder="全部状态" style="width: 140px">
            <el-option label="全部状态" value="" />
            <el-option label="待处理" value="pending" />
            <el-option label="已通过" value="passed" />
            <el-option label="待审核" value="auditing" />
          </el-select>
        </div>
        <div class="filter-item">
          <span class="label">负责人</span>
          <el-select v-model="queryParams.person" placeholder="全部" style="width: 140px">
            <el-option label="全部" value="" />
            <el-option label="李四" value="lisi" />
          </el-select>
        </div>
        <div class="filter-item">
          <span class="label">执行时间</span>
          <el-date-picker
            v-model="queryParams.timeRange"
            type="datetimerange"
            range-separator="至"
            start-placeholder="开始时间"
            end-placeholder="结束时间"
            format="YYYY-MM-DD HH:mm"
            value-format="YYYY-MM-DD HH:mm"
            style="width: 320px"
          />
        </div>
      </div>
      <div class="filter-actions">
        <el-button class="refresh-btn" icon="Refresh" circle />
        <el-button type="primary" class="search-btn" @click="handleSearch">查询</el-button>
      </div>
    </div>

    <!-- 3. Data Table Area -->
    <el-table
      :data="tableData"
      style="width: 100%; border: 1px solid #E5E7EB; border-radius: 4px;"
      :header-cell-style="{ background: '#F3F4F6', color: '#111827', height: '48px', fontWeight: 'bold' }"
      :row-style="{ height: '48px', color: '#111827' }"
    >
      <el-table-column type="selection" width="50" />
      <el-table-column prop="device" label="维保设备" width="180" align="center">
        <template #default="scope">
          <el-tooltip
            v-if="scope.row.device.includes('指定设备')"
            effect="dark"
            placement="top"
            :show-after="200"
            popper-class="device-tooltip"
          >
            <template #content>
              <div style="max-width: 300px; line-height: 1.5;">
                设备A, 设备B, 设备C, 设备D, 设备E, 设备F
              </div>
            </template>
            <span style="cursor: pointer; border-bottom: 1px dashed #666;">{{ scope.row.device }}</span>
          </el-tooltip>
          <span v-else>{{ scope.row.device }}</span>
        </template>
      </el-table-column>
      <el-table-column prop="person" label="负责人" width="100" align="center" />
      <el-table-column prop="contact" label="联系方式" width="140" align="center" />
      <el-table-column prop="time" label="执行时间" width="180" align="center" />
      <el-table-column label="巡检结果" width="120" align="center">
        <template #default="scope">
          <el-tag v-if="scope.row.result === '正常'" type="success" effect="light" class="custom-tag success-tag">
            正常
          </el-tag>
          <span v-else>{{ scope.row.result }}</span>
        </template>
      </el-table-column>
      <el-table-column label="状态" width="120" align="center">
        <template #default="scope">
          <el-tag v-if="scope.row.status === '已通过'" type="primary" effect="light" class="custom-tag primary-tag">
            已通过
          </el-tag>
          <el-tag v-else-if="scope.row.status === '待处理'" type="warning" effect="light" class="custom-tag warning-tag">
            待处理
          </el-tag>
           <el-tag v-else-if="scope.row.status === '待审核'" type="danger" effect="light" class="custom-tag danger-tag">
            待审核
          </el-tag>
          <span v-else>{{ scope.row.status }}</span>
        </template>
      </el-table-column>
      <el-table-column label="操作" min-width="100" align="center">
        <template #default="scope">
          <div class="action-cell" style="justify-content: center;">
            <el-button type="primary" class="action-btn-block" @click="handleAction(scope.row)">
              {{ scope.row.status === '待处理' ? '处理' : (scope.row.status === '待审核' ? '审核' : '查看') }}
            </el-button>
          </div>
        </template>
      </el-table-column>
    </el-table>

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
 * 工单查询参数
 */
const queryParams = ref({
  status: 'pending', // 默认显示待处理
  person: '',
  timeRange: []
})

const handleSearch = () => {
  console.log('Searching...', queryParams.value)
}

/**
 * 工单操作处理
 * 根据工单当前状态跳转到维保过程页面(MaintenanceProcess)的不同模式
 * @param row 工单数据行
 */
const handleAction = (row) => {
  // If status is pending ('待处理'), go to process page
  if (row.status === '待处理') {
    router.push({ name: 'MaintenanceProcess', query: { id: row.id } })
  } else if (row.status === '待审核') {
    router.push({ name: 'MaintenanceProcess', query: { id: row.id, mode: 'audit' } })
  } else {
    // For other statuses like '查看', we can also reuse the process page in read-only mode or similar
    router.push({ name: 'MaintenanceProcess', query: { id: row.id, mode: 'view' } })
  }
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

// Mock Data
const tableData = ref([
  {
    id: 1,
    device: '指定设备 (6)',
    person: '李四',
    contact: '13xxxxxxxxx',
    time: '2025-11-19 10:25:30',
    result: '正常',
    status: '已通过'
  },
  {
    id: 2,
    device: '所有设备',
    person: '',
    contact: '',
    time: '',
    result: '',
    status: '待处理'
  },
  {
    id: 3,
    device: '所有设备',
    person: '',
    contact: '',
    time: '2025-11-19 10:25:30',
    result: '正常',
    status: '待审核'
  }
])
</script>

<style scoped>
.maintenance-order {
  padding: 0;
  background-color: white;
  min-height: 100%;
}

.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
  margin-bottom: 20px;
}

.filter-area {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  border: 1px solid #E5E7EB;
  border-radius: 4px;
  margin-bottom: 16px;
  background-color: #fff;
}

.filter-controls {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.filter-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.filter-actions {
  display: flex;
  gap: 12px;
  align-items: center;
}

.filter-item .label {
  font-size: 14px;
  color: #374151;
}

.refresh-btn {
  background-color: #F3F4F6;
  border: 1px solid #D1D5DB;
  color: #6B7280;
}

.search-btn {
  /* Removed manual color */
}

.badges {
  display: flex;
  gap: 8px;
}

.badge {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: bold;
}

.badge.yellow {
  background-color: #FCD34D;
  color: #92400E;
}

/* Custom Tag Styles to match description strictly */
.custom-tag {
  border-radius: 4px;
  padding: 0 8px;
  height: 24px;
  line-height: 22px;
  border: none;
}

.success-tag {
  background-color: #DEF7EC;
  color: #03543F;
}

.primary-tag {
  background-color: #E1EFFE;
  color: #1E429F;
}

.warning-tag {
  background-color: #FEF3C7;
  color: #92400E;
}

.danger-tag {
  background-color: #FEF2F2;
  color: #991B1B;
}

.action-cell {
  display: flex;
  align-items: center;
  gap: 4px;
  cursor: pointer;
}

.action-btn {
  font-size: 14px;
}

.action-btn-block {
  background-color: #165DFF;
  border-color: #165DFF;
  color: white;
  border-radius: 4px;
  padding: 4px 12px;
  height: 28px;
  font-size: 12px;
}

.more-icon {
  font-size: 12px;
  color: #165DFF;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>
