<template>
  <!--
    维保工单处理 (MaintenanceProcess)
    业务功能：
    1. 工单处理: 维保人员填写巡检结果、说明，上传佐证材料，勾选点检项目。
    2. 工单审核: 管理人员对已提交的工单进行审核，支持通过或驳回（填写驳回原因）。
    3. 流程查看: 查看工单的流转历史（Timeline），包括操作人、时间及状态变更。
    4. 模式切换: 根据路由参数(mode)自适应展示为处理模式、审核模式或只读查看模式。
  -->
  <div class="maintenance-process">
    <div class="page-header">
      <div class="header-left">
        <el-icon class="back-icon" @click="$router.back()"><Back /></el-icon>
        <span class="title">维保工单{{ isAuditMode ? '审核' : (isReadOnly ? '查看' : '处理') }}</span>
      </div>
    </div>

    <div class="process-container">
      <!-- Left: Main Operation Area -->
      <div class="main-operation">
        <!-- Basic Info -->
        <div class="info-section">
          <div class="info-row">
            <span class="label">维保执行时间</span>
            <span class="value">2025-11-19 10:25:30</span>
          </div>
          <div class="info-row">
            <span class="label">工单状态</span>
            <el-tag v-if="isReadOnly" type="primary" effect="light" class="status-tag">已处理</el-tag>
            <el-tag v-else-if="isAuditMode" type="warning" effect="light" class="status-tag">待审核</el-tag>
            <el-tag v-else type="warning" effect="light" class="status-tag">待处理</el-tag>
          </div>
        </div>

        <!-- Device Info -->
        <div class="device-section">
          <div class="device-header" @click="toggleDeviceCollapse">
            <span>XX 设备 负压风机 A100</span>
            <el-icon class="collapse-icon" :class="{ 'is-collapsed': isDeviceCollapsed }"><ArrowDown /></el-icon>
          </div>
          
          <div class="device-content" v-show="!isDeviceCollapsed">
            <!-- Left: Inspection Result & Evidence (50%) -->
            <div class="device-left">
              <div class="device-form">
                <div class="form-item">
                  <div class="label">巡检结果</div>
                  <!-- Read-Only or Audit Mode: Tag -->
                  <div v-if="isReadOnly || isAuditMode">
                    <el-tag v-if="form.result === 'normal'" type="success" effect="light" class="custom-tag success-tag">正常</el-tag>
                    <el-tag v-else type="danger" effect="light" class="custom-tag danger-tag">异常</el-tag>
                  </div>
                  <!-- Edit Mode: Radio Group -->
                  <el-radio-group v-else v-model="form.result">
                    <el-radio label="normal">正常</el-radio>
                    <el-radio label="abnormal">异常</el-radio>
                  </el-radio-group>
                </div>

                <div class="form-item">
                  <div class="label">巡检说明</div>
                  <el-input 
                    v-model="form.remark" 
                    type="textarea"
                    :rows="2"
                    :disabled="isReadOnly || isAuditMode"
                    placeholder="请输入巡检说明" 
                    style="width: 100%"
                  />
                </div>

                <div class="form-item">
                  <div class="label">佐证材料</div>
                  
                  <!-- Read-Only or Audit Mode: Image Grid -->
                  <div v-if="isReadOnly || isAuditMode" class="evidence-grid">
                    <el-image 
                      v-for="(url, index) in uploadedImages" 
                      :key="index"
                      :src="url" 
                      :preview-src-list="uploadedImages"
                      fit="cover"
                      class="evidence-img"
                    />
                  </div>

                  <!-- Edit Mode: Upload -->
                  <el-upload
                    v-else
                    class="upload-demo"
                    drag
                    action="#"
                    multiple
                    :limit="5"
                    list-type="picture"
                  >
                    <el-icon class="el-icon--upload"><upload-filled /></el-icon>
                    <div class="el-upload__text">
                      将文件拖到此处，或<em>点击上传</em>
                    </div>
                    <template #tip>
                      <div class="el-upload__tip">
                        支持上传多个图片或视频
                      </div>
                    </template>
                  </el-upload>
                </div>
              </div>
            </div>

            <!-- Right: Inspection Checklist (50%) -->
            <div class="device-right">
              <div class="checklist-title">点检项目</div>
              <div class="checklist-items">
                <div v-for="(item, index) in checklist" :key="item.id" class="checklist-item">
                  <div class="item-header">
                    <div class="item-name">
                      <span>{{ index + 1 }}. {{ item.name }}</span>
                      <el-tooltip :content="item.desc" placement="top">
                        <el-icon class="help-icon"><QuestionFilled /></el-icon>
                      </el-tooltip>
                    </div>
                    <div v-if="isReadOnly || isAuditMode">
                      <el-tag v-if="item.status" type="success" effect="dark" class="status-block">通过</el-tag>
                      <el-tag v-else type="danger" effect="dark" class="status-block">未过</el-tag>
                    </div>
                    <el-switch
                      v-else
                      v-model="item.status"
                      inline-prompt
                      active-text="通过"
                      inactive-text="未过"
                      active-color="#13ce66"
                      inactive-color="#ff4949"
                    />
                  </div>
                  <el-input
                    v-model="item.remark"
                    placeholder="请输入备注说明"
                    size="small"
                    class="item-remark"
                    :disabled="isReadOnly || isAuditMode"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Device Switcher (Mock) -->
        <div class="device-switcher">
          <span>XX 设备 负压风机 A100</span>
          <el-icon class="arrow-icon"><ArrowRight /></el-icon>
        </div>

        <!-- Bottom Actions -->
        <div class="bottom-actions">
          <template v-if="isAuditMode">
            <el-button type="success" plain class="action-btn" @click="handlePass">审核通过</el-button>
            <el-button type="danger" plain class="action-btn" @click="handleReject">审核不通过</el-button>
          </template>
          <template v-else-if="!isReadOnly">
            <el-button type="primary" plain class="action-btn">暂存</el-button>
            <el-button type="primary" class="action-btn">提交审核</el-button>
          </template>
          <template v-else>
            <el-button type="warning" plain class="action-btn">撤回</el-button>
            <el-button type="danger" plain class="action-btn">删除</el-button>
          </template>
        </div>
      </div>

      <!-- Right: Timeline -->
      <div class="timeline-area">
        <el-timeline>
          <el-timeline-item
            v-for="(activity, index) in activities"
            :key="index"
            :type="activity.type"
            :color="activity.color"
            :timestamp="activity.timestamp"
            placement="top"
          >
            <div class="timeline-content">
              <div class="timeline-status">{{ activity.status }}</div>
              <div class="timeline-user">{{ activity.user }}</div>
              <div class="timeline-info" v-if="activity.info">{{ activity.info }}</div>
            </div>
          </el-timeline-item>
        </el-timeline>
      </div>
    </div>

    <!-- Reject Dialog -->
    <el-dialog v-model="rejectDialogVisible" title="审核不通过" width="400px">
      <el-input
        v-model="rejectReason"
        type="textarea"
        :rows="3"
        placeholder="请输入不通过原因"
      />
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="rejectDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="confirmReject">确认</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'

const route = useRoute()
// 根据路由参数判断当前页面模式
const isReadOnly = computed(() => route.query.mode === 'view')  // 查看模式
const isAuditMode = computed(() => route.query.mode === 'audit') // 审核模式

// 表单数据
const form = ref({
  result: 'normal',
  remark: '冷却塔 A1 - 温度监测 温度正常'
})

// ===================== 审核逻辑 =====================
const rejectDialogVisible = ref(false)
const rejectReason = ref('')

const handlePass = () => {
  ElMessage.success('审核通过')
  // Go back or refresh
}

const handleReject = () => {
  rejectReason.value = ''
  rejectDialogVisible.value = true
}

const confirmReject = () => {
  if (!rejectReason.value) {
    ElMessage.warning('请输入不通过原因')
    return
  }
  ElMessage.success('已拒绝')
  rejectDialogVisible.value = false
}

// Mock uploaded images for view mode
const uploadedImages = ref([
  'https://fuss10.elemecdn.com/e/5d/4a731a90594a4af544c0c25941171jpeg.jpeg',
  'https://fuss10.elemecdn.com/a/3f/3302e58f9a181d2509f3dc0fa68b0jpeg.jpeg'
])

const isDeviceCollapsed = ref(false)

const toggleDeviceCollapse = () => {
  isDeviceCollapsed.value = !isDeviceCollapsed.value
}

const checklist = ref([
  { id: 1, name: '电机温度检查', desc: '使用红外测温仪测量电机外壳温度，正常范围 < 80°C', status: true, remark: '' },
  { id: 2, name: '皮带张力测试', desc: '检查皮带松紧度，下压 10mm 为宜', status: false, remark: '皮带过松' },
  { id: 3, name: '润滑油位确认', desc: '油位应在视窗 1/2 至 2/3 处', status: true, remark: '' },
  { id: 4, name: '异常噪音监听', desc: '听诊棒检查轴承是否有异响', status: false, remark: '有异响' }
])

const activities = [
  {
    status: '待处理',
    timestamp: '2025-11-19 10:25:30',
    user: '系统自动生成',
    color: '#165DFF'
  },
  {
    status: '已驳回',
    timestamp: '2025-11-18 15:30:00',
    user: '王经理',
    info: '驳回原因：材料不足',
    color: '#F56C6C' // Red for reject
  },
  {
    status: '待审核',
    timestamp: '2025-11-18 10:00:00',
    user: '小明',
    color: '#E6A23C' // Orange for warning
  }
]
</script>

<style scoped>
.maintenance-process {
  background-color: #fff;
  min-height: 100%;
  padding: 20px;
}

.page-header {
  margin-bottom: 20px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.back-icon {
  font-size: 20px;
  color: #165DFF;
  cursor: pointer;
}

.title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

.process-container {
  display: flex;
  gap: 20px;
}

.main-operation {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.info-section {
  background-color: #F9FAFB;
  border-radius: 4px;
  padding: 16px;
  display: flex;
  gap: 40px;
}

.info-row {
  display: flex;
  align-items: center;
  gap: 12px;
}

.info-row .label {
  color: #6B7280;
  font-size: 14px;
}

.info-row .value {
  color: #111827;
  font-weight: 500;
}

.device-section {
  border: 1px solid #E5E7EB;
  border-radius: 4px;
  overflow: hidden;
}

.device-header {
  background-color: #F3F4F6;
  padding: 12px 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  cursor: pointer;
  font-weight: bold;
  color: #111827;
}

.device-content {
  padding: 20px;
  display: flex;
}

.device-left {
  flex: 1;
  padding-right: 24px;
  border-right: 1px solid #E5E7EB;
}

.device-right {
  flex: 1;
  padding-left: 24px;
}

.form-item {
  margin-bottom: 16px;
}

.form-item .label {
  font-size: 14px;
  font-weight: 500;
  color: #374151;
  margin-bottom: 8px;
}

.evidence-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(80px, 1fr));
  gap: 8px;
}

.evidence-img {
  width: 100%;
  height: 80px;
  border-radius: 4px;
  border: 1px solid #E5E7EB;
}

.checklist-title {
  font-size: 14px;
  font-weight: 500;
  color: #374151;
  margin-bottom: 8px;
}

.status-block {
  min-width: 60px;
  text-align: center;
  border-radius: 4px;
}

.checklist-item {
  display: flex;
  flex-direction: column;
  padding: 12px;
  border-bottom: 1px solid #F3F4F6;
  gap: 8px;
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.item-name {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  color: #374151;
}

.help-icon {
  color: #9CA3AF;
  font-size: 14px;
  cursor: help;
}

.item-remark {
  margin-top: 4px;
}

.device-switcher {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  background-color: #F9FAFB;
  border-radius: 4px;
  color: #6B7280;
  cursor: pointer;
  margin-top: auto; /* Push to bottom of flex container if needed */
}

.bottom-actions {
  display: flex;
  justify-content: center;
  gap: 16px;
  margin-top: 20px;
  padding-bottom: 20px;
}

.action-btn {
  width: 120px;
}

.timeline-area {
  width: 300px;
  background-color: #F9FAFB;
  padding: 20px;
  border-radius: 4px;
}

.timeline-status {
  font-weight: bold;
  color: #111827;
  margin-bottom: 4px;
}

.timeline-user {
  font-size: 12px;
  color: #6B7280;
  margin-bottom: 4px;
}

.timeline-info {
  font-size: 12px;
  color: #EF4444;
  background-color: #FEF2F2;
  padding: 4px 8px;
  border-radius: 4px;
  margin-top: 4px;
}

/* Custom Tag Styles */
.custom-tag {
  border-radius: 4px;
  padding: 0 12px;
  height: 24px;
  line-height: 24px;
  border: none;
}
.success-tag {
  background-color: #DEF7EC;
  color: #03543F;
}
.danger-tag {
  background-color: #FDE8E8;
  color: #9B1C1C;
}

.status-tag {
  border: none;
  font-weight: 500;
}

.collapse-icon {
  transition: transform 0.3s;
}

.collapse-icon.is-collapsed {
  transform: rotate(-90deg);
}
</style>
