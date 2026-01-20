<template>
  <div class="alarm-settings-page">
    <!-- 1. Top Header -->
    <header class="page-header">
      <div class="header-title">告警设置</div>
    </header>

    <!-- 2. Tab Section -->
    <div class="tabs-container">
      <div 
        class="tab-item" 
        :class="{ active: activeTab === 'rules' }"
        @click="activeTab = 'rules'"
      >
        告警规则
      </div>
      <div 
        class="tab-item" 
        :class="{ active: activeTab === 'push' }"
        @click="activeTab = 'push'"
      >
        告警推送
      </div>
    </div>

    <!-- 3. Alarm Push Content (Shown when activeTab is 'push') -->
    <div v-if="activeTab === 'push'" class="tab-content">
      
      <!-- 4. Contact Management Module -->
      <div class="module-section">
        <div class="module-header">
          <div class="module-title">联系人管理</div>
          <el-button type="primary" class="add-btn" @click="handleAddContact">
            <el-icon><Plus /></el-icon> 新增联系人
          </el-button>
        </div>
        
        <div class="table-container">
          <el-table 
            :data="contactList" 
            style="width: 100%" 
            class="custom-table" 
            header-row-class-name="custom-header"
            border
          >
            <el-table-column prop="name" label="姓名" />
            <el-table-column prop="phone" label="手机号" align="center" />
            <el-table-column prop="email" label="邮箱" />
            <el-table-column prop="webhook" label="Webhook 地址">
               <template #default="scope">
                 {{ scope.row.webhook || '-' }}
               </template>
            </el-table-column>
            <el-table-column prop="group" label="所属组" align="center" />
            <el-table-column prop="company" label="所属企业" />
            <el-table-column label="操作" width="120" align="center">
              <template #default="scope">
                <div class="action-icons">
                  <el-icon class="action-icon" @click="handleEditContact(scope.row)"><Edit /></el-icon>
                  <el-icon class="action-icon" @click="handleDeleteContact(scope.row)"><Delete /></el-icon>
                </div>
              </template>
            </el-table-column>
          </el-table>
          
          <div class="pagination-container">
            <el-pagination
              v-model:current-page="contactPage"
              v-model:page-size="contactSize"
              :page-sizes="[10, 20, 50, 100]"
              :background="true"
              layout="total, sizes, prev, pager, next, jumper"
              :total="contactTotal"
              @size-change="handleContactSizeChange"
              @current-change="handleContactPageChange"
            />
          </div>
        </div>
      </div>

      <!-- 5. Contact Group Management Module -->
      <div class="module-section">
        <div class="module-header">
          <div class="module-title">联系人组管理</div>
          <el-button type="primary" class="add-btn" @click="handleAddGroup">
            <el-icon><Plus /></el-icon> 新增联系人组
          </el-button>
        </div>
        
        <div class="table-container">
          <el-table 
            :data="groupList" 
            style="width: 100%" 
            class="custom-table" 
            header-row-class-name="custom-header"
            border
          >
            <el-table-column prop="name" label="联系人组名称" />
            <el-table-column prop="count" label="成员数" />
            <el-table-column label="操作" width="120" align="center">
              <template #default="scope">
                <div class="action-icons">
                  <el-icon class="action-icon" @click="handleEditGroup(scope.row)"><Edit /></el-icon>
                  <el-icon class="action-icon" @click="handleDeleteGroup(scope.row)"><Delete /></el-icon>
                </div>
              </template>
            </el-table-column>
          </el-table>
          
          <div class="pagination-container">
            <el-pagination
              v-model:current-page="groupPage"
              v-model:page-size="groupSize"
              :page-sizes="[10, 20, 50, 100]"
              :background="true"
              layout="total, sizes, prev, pager, next, jumper"
              :total="groupTotal"
              @size-change="handleGroupSizeChange"
              @current-change="handleGroupPageChange"
            />
          </div>
        </div>
      </div>

    </div>

    <!-- Alarm Rules Content -->
    <div v-else class="tab-content rules-content">
      <!-- Top Area -->
      <div class="rules-header">
        <div class="rules-controls">
          <div class="left-controls">
            <el-dropdown trigger="click" @command="handleDeviceSelect">
              <el-button type="primary" class="device-select-btn">
                选择设备 <el-icon class="el-icon--right"><ArrowDown /></el-icon>
              </el-button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="device1">设备 01</el-dropdown-item>
                  <el-dropdown-item command="device2">设备 02</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
          
          <div class="right-controls">
            <el-button type="primary" class="action-btn" @click="saveTemplate">
              <el-icon><Plus /></el-icon> 保存模板
            </el-button>
            <el-button type="primary" class="action-btn" @click="addRule">
              <el-icon><Plus /></el-icon> 新增告警规则
            </el-button>
          </div>
        </div>
      </div>

      <!-- Table Area -->
      <div class="table-container">
        <el-table 
          :data="rulesList" 
          style="width: 100%" 
          class="custom-table" 
          header-row-class-name="custom-header"
          border
          @selection-change="handleSelectionChange"
        >
          <el-table-column type="selection" width="55" align="center" />
          <el-table-column prop="name" label="规则名称" />
          <el-table-column prop="type" label="规则类型" align="center" />
          <el-table-column label="告警级别" align="center">
            <template #default="scope">
               <span class="level-tag" :class="getLevelClass(scope.row.level)">
                 {{ scope.row.level }}
               </span>
            </template>
          </el-table-column>
          <el-table-column prop="contact" label="告警联系人" align="center">
            <template #default="scope">
              {{ scope.row.contact || '' }}
            </template>
          </el-table-column>
          <el-table-column label="状态" align="center" width="150">
            <template #default="scope">
              <div class="status-cell">
                <el-switch 
                  v-model="scope.row.status" 
                  style="--el-switch-on-color: #165DFF; --el-switch-off-color: #D1D5DB"
                />
                <span class="status-text">{{ scope.row.status ? '已启用' : '已禁用' }}</span>
              </div>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" align="center">
            <template #default="scope">
               <div class="action-buttons">
                 <el-button type="primary" size="small" @click="editRule(scope.row)">修改</el-button>
                 <el-button type="danger" size="small" @click="deleteRule(scope.row)">删除</el-button>
               </div>
            </template>
          </el-table-column>
        </el-table>
        
        <div class="pagination-container">
          <el-pagination
            v-model:current-page="rulesPage"
            v-model:page-size="rulesSize"
            :page-sizes="[10, 20, 50, 100]"
            :background="true"
            layout="total, sizes, prev, pager, next, jumper"
            :total="rulesTotal"
            @size-change="handleRulesSizeChange"
            @current-change="handleRulesPageChange"
          />
        </div>
      </div>
    </div>

    <!-- New Contact Dialog -->
    <el-dialog
      v-model="contactDialogVisible"
      title="新建联系人"
      width="400px"
      :close-on-click-modal="false"
      class="custom-dialog"
      align-center
    >
      <div class="form-container">
        <!-- Name -->
        <div class="form-item">
          <div class="form-label">
            <span class="required-star">*</span> 联系人名称
          </div>
          <el-input 
            v-model="contactForm.name" 
            placeholder="请输入" 
            class="dialog-input"
          />
        </div>

        <!-- Phone -->
        <div class="form-item">
          <div class="form-label">手机号码</div>
          <el-input 
            v-model="contactForm.phone" 
            placeholder="请输入" 
            class="dialog-input"
          >
            <template #suffix>
              <el-icon class="help-icon"><QuestionFilled /></el-icon>
            </template>
          </el-input>
        </div>

        <!-- Email -->
        <div class="form-item">
          <div class="form-label">邮箱</div>
          <div class="input-with-button">
            <el-input 
              v-model="contactForm.email" 
              placeholder="请输入" 
              class="dialog-input"
            />
            <el-button size="small" class="suffix-btn" @click="verifyEmail">验证</el-button>
          </div>
        </div>

        <!-- Webhook -->
        <div class="form-item">
          <div class="form-label-row">
            <span class="form-label">钉钉 / 企业微信 Webhook 地址</span>
            <div class="status-tags">
              <span class="status-tag available">可用</span>
              <span class="status-tag unavailable">不可用</span>
            </div>
          </div>
          <div class="input-with-button">
             <el-input 
              v-model="contactForm.webhook" 
              placeholder="请输入" 
              class="dialog-input"
            />
            <el-button size="small" class="suffix-btn" @click="testWebhook">测试</el-button>
          </div>
        </div>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="contactDialogVisible = false" class="cancel-btn">取消</el-button>
          <el-button 
            type="primary" 
            @click="submitContact" 
            class="confirm-btn"
            :disabled="!contactForm.name"
          >
            确定
          </el-button>
        </span>
      </template>
    </el-dialog>

    <!-- New Contact Group Dialog -->
    <el-dialog
      v-model="groupDialogVisible"
      title="新建联系人组"
      width="600px"
      :close-on-click-modal="false"
      class="custom-dialog"
      align-center
    >
      <div class="form-container">
        <!-- Group Name -->
        <div class="form-item">
          <div class="form-label">
            <span class="required-star">*</span> 联系人组名称
          </div>
          <el-input 
            v-model="groupForm.name" 
            placeholder="请输入" 
            class="dialog-input"
            style="width: 300px"
          />
        </div>

        <!-- Remark -->
        <div class="form-item">
          <div class="form-label">备注</div>
          <el-input 
            v-model="groupForm.remark" 
            placeholder="请输入" 
            class="dialog-input"
             style="width: 300px"
          />
        </div>

        <!-- Contact Selection Area -->
        <div class="contact-selection-area">
          <div class="area-title">选择联系人</div>
          <div class="transfer-container">
            <!-- Left: Available Contacts -->
            <div class="transfer-panel">
              <div class="panel-header">已有联系人 ({{ selectedContactsLeft.length }}/{{ allContacts.length }})</div>
              <el-input 
                v-model="searchLeft" 
                placeholder="联系人名称" 
                prefix-icon="Search"
                class="search-input"
              />
              <div class="contact-list">
                <el-checkbox-group v-model="selectedContactsLeft">
                  <div v-for="contact in filteredAllContacts" :key="contact.id" class="contact-item">
                     <el-checkbox :label="contact.id">{{ contact.name }}</el-checkbox>
                  </div>
                </el-checkbox-group>
              </div>
            </div>

            <!-- Middle: Action Buttons -->
            <div class="transfer-actions">
               <el-button 
                 type="primary" 
                 icon="ArrowRight" 
                 circle 
                 @click="moveToRight"
                 :disabled="selectedContactsLeft.length === 0"
               />
               <el-button 
                 type="primary" 
                 icon="ArrowLeft" 
                 circle 
                 @click="moveToLeft"
                 :disabled="selectedContactsRight.length === 0"
               />
            </div>

            <!-- Right: Selected Contacts -->
            <div class="transfer-panel">
              <div class="panel-header">已选联系人 ({{ finalSelectedContacts.length }}/{{ finalSelectedContacts.length }})</div>
               <el-input 
                v-model="searchRight" 
                placeholder="联系人名称" 
                prefix-icon="Search"
                class="search-input"
              />
              <div class="contact-list">
                <el-checkbox-group v-model="selectedContactsRight">
                  <div v-for="contact in filteredSelectedContacts" :key="contact.id" class="contact-item">
                     <el-checkbox :label="contact.id">{{ contact.name }}</el-checkbox>
                  </div>
                </el-checkbox-group>
                <div v-if="finalSelectedContacts.length === 0" class="empty-text">未选择</div>
              </div>
            </div>
          </div>
        </div>

      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="groupDialogVisible = false" class="cancel-btn">取消</el-button>
          <el-button 
            type="primary" 
            @click="submitGroup" 
            class="confirm-btn"
            :disabled="!groupForm.name || finalSelectedContacts.length === 0"
          >
            确定
          </el-button>
        </span>
      </template>
    </el-dialog>

    <!-- New Alarm Rule Dialog -->
    <el-dialog
      v-model="ruleDialogVisible"
      title="新增告警规则"
      width="800px"
      :close-on-click-modal="false"
      class="custom-dialog"
      align-center
      :show-close="false"
    >
      <!-- Tabs -->
      <div class="dialog-tabs">
        <div 
          class="dialog-tab-item" 
          :class="{ active: ruleForm.type === 'device' }"
          @click="ruleForm.type = 'device'"
        >
          设备告警
        </div>
        <div 
          class="dialog-tab-item" 
          :class="{ active: ruleForm.type === 'offline' }"
          @click="ruleForm.type = 'offline'"
        >
          离线告警
        </div>
      </div>

      <div class="form-container" style="margin-top: 20px;">
        
        <!-- Device Alarm Content -->
        <div v-if="ruleForm.type === 'device'" class="rule-content">
          <!-- Alarm Content -->
          <div class="form-item" style="flex-direction: row; align-items: center;">
            <div class="form-label">告警内容</div>
            <el-input 
              v-model="ruleForm.device.content" 
              placeholder="请输入" 
              style="flex: 1"
            />
          </div>

          <!-- Alarm Level -->
          <div class="form-item" style="flex-direction: row; align-items: center;">
            <div class="form-label">告警级别</div>
            <div class="level-selector">
              <div 
                class="level-option" 
                :class="{ active: ruleForm.device.level === 'reminder' }"
                @click="ruleForm.device.level = 'reminder'"
              >
                <div class="color-block blue"></div>
                <span>提醒</span>
              </div>
              <div 
                class="level-option" 
                :class="{ active: ruleForm.device.level === 'warning' }"
                @click="ruleForm.device.level = 'warning'"
              >
                <div class="color-block orange"></div>
                <span>警告</span>
              </div>
              <div 
                class="level-option" 
                :class="{ active: ruleForm.device.level === 'fatal' }"
                @click="ruleForm.device.level = 'fatal'"
              >
                <div class="color-block red"></div>
                <span>致命</span>
              </div>
            </div>
          </div>

          <!-- Trigger Area -->
          <div class="trigger-area">
            <!-- Conditions Area -->
            <div class="form-item">
              <div class="form-label-row">
                <div class="form-label">触发条件</div>
                <el-button type="primary" link icon="Plus" @click="addCondition">新增条件</el-button>
              </div>
              <div class="conditions-list">
                <div v-for="(condition, index) in ruleForm.device.conditions" :key="index" class="condition-row">
                  <span class="text-label">若</span>
                  <el-select v-model="condition.metric" placeholder="采集点-指标" style="width: 160px">
                    <el-option label="采集点1-指标1" value="m1" />
                  </el-select>
                  <el-select v-model="condition.operator" placeholder="运算符" style="width: 100px">
                    <el-option label="≥" value=">=" />
                  </el-select>
                  <el-input v-model="condition.value" placeholder="请输入" style="width: 100px" />
                  <span class="text-label">单位</span>
                  <el-select v-if="index < ruleForm.device.conditions.length - 1" v-model="condition.logic" placeholder="逻辑" style="width: 90px">
                    <el-option label="并且" value="and" />
                    <el-option label="或者" value="or" />
                  </el-select>
                  <el-button type="danger" link icon="Close" @click="removeCondition(index)" />
                </div>
              </div>
            </div>

            <!-- Trigger Logic -->
            <div class="form-item">
              <div class="trigger-row">
                <span class="text-label">满足上述条件 连续触发</span>
                <el-input v-model="ruleForm.device.triggerCount" placeholder="请输入" style="width: 80px" />
                <span class="text-label">次 则告警</span>
              </div>
            </div>
          </div>

          <!-- Notification Switch -->
          <div class="form-item" style="flex-direction: row; align-items: center;">
            <div class="form-label">告警通知</div>
            <el-switch v-model="ruleForm.device.notification" active-value="on" inactive-value="off" />
          </div>

          <!-- Contact Group -->
          <div class="form-item" style="flex-direction: row; align-items: center;">
            <div class="form-label">联系人组</div>
            <el-select 
              v-model="ruleForm.device.contactGroup" 
              multiple 
              placeholder="请选择联系人组" 
              style="width: 350px"
            >
              <el-option 
                v-for="group in groupList" 
                :key="group.id" 
                :label="group.name" 
                :value="group.id" 
              />
            </el-select>
          </div>

          <!-- Message Template -->
          <div class="form-item" style="flex-direction: row; align-items: flex-start;">
            <div class="form-label" style="margin-top: 5px;">消息模板</div>
            <div style="display: flex; flex-direction: column; flex: 1;">
              <div class="input-with-button" style="width: 100%;">
                <el-input 
                  v-model="ruleForm.device.template" 
                  type="textarea"
                  :rows="2"
                  placeholder="请输入" 
                  style="flex: 1"
                />
                <span class="text-btn" @click="testTemplate">测试</span>
              </div>
              <div class="sub-label" style="margin-top: 4px;">可用变量：{alert_rule_title}, {device_code}, {device_name}, {project_name}, {alert_title}</div>
            </div>
          </div>
        </div>

        <!-- Offline Alarm Content -->
        <div v-else class="rule-content">
          <!-- Alarm Content -->
          <div class="form-item" style="flex-direction: row; align-items: center;">
            <div class="form-label">告警内容</div>
            <el-input 
              v-model="ruleForm.offline.content" 
              placeholder="请输入" 
              style="flex: 1"
            />
          </div>

          <!-- Alarm Level -->
          <div class="form-item" style="flex-direction: row; align-items: center;">
            <div class="form-label">告警级别</div>
            <div class="level-selector">
              <div 
                class="level-option" 
                :class="{ active: ruleForm.offline.level === 'reminder' }"
                @click="ruleForm.offline.level = 'reminder'"
              >
                <div class="color-block blue"></div>
                <span>提醒</span>
              </div>
              <div 
                class="level-option" 
                :class="{ active: ruleForm.offline.level === 'warning' }"
                @click="ruleForm.offline.level = 'warning'"
              >
                <div class="color-block orange"></div>
                <span>警告</span>
              </div>
              <div 
                class="level-option" 
                :class="{ active: ruleForm.offline.level === 'fatal' }"
                @click="ruleForm.offline.level = 'fatal'"
              >
                <div class="color-block red"></div>
                <span>致命</span>
              </div>
            </div>
          </div>

          <!-- Offline Duration -->
          <div class="form-item">
            <div class="form-label">离线时长条件</div>
            <div class="sub-label">当设备离线时长超过以下阈值时报警</div>
            <div class="duration-inputs">
              <el-input v-model="ruleForm.offline.days" placeholder="请输入" style="width: 100px" />
              <span class="text-label">天</span>
              <el-input v-model="ruleForm.offline.hours" placeholder="请输入" style="width: 100px" />
              <span class="text-label">小时</span>
            </div>
          </div>

          <!-- Notification Switch -->
          <div class="form-item" style="flex-direction: row; align-items: center;">
            <div class="form-label">告警通知</div>
            <el-switch v-model="ruleForm.offline.notification" active-value="on" inactive-value="off" />
          </div>

          <!-- Contact Group -->
          <div class="form-item" style="flex-direction: row; align-items: center;">
            <div class="form-label">联系人组</div>
            <el-select 
              v-model="ruleForm.offline.contactGroup" 
              multiple 
              placeholder="请选择联系人组" 
              style="width: 350px"
            >
              <el-option 
                v-for="group in groupList" 
                :key="group.id" 
                :label="group.name" 
                :value="group.id" 
              />
            </el-select>
          </div>

          <!-- Message Template -->
          <div class="form-item" style="flex-direction: row; align-items: flex-start;">
            <div class="form-label" style="margin-top: 5px;">消息模板</div>
            <div style="display: flex; flex-direction: column; flex: 1;">
              <div class="input-with-button" style="width: 100%;">
                <el-input 
                  v-model="ruleForm.offline.template" 
                  type="textarea"
                  :rows="2"
                  placeholder="请输入" 
                  style="flex: 1"
                />
                <span class="text-btn" @click="testTemplate">测试</span>
              </div>
              <div class="sub-label" style="margin-top: 4px;">可用变量：{alert_rule_title}, {device_code}, {device_name}, {project_name}, {alert_title}</div>
            </div>
          </div>
        </div>

      </div>
      <template #footer>
        <div class="dialog-footer center-footer">
          <el-button 
            type="primary" 
            @click="submitRule" 
            class="save-btn"
            :disabled="!isRuleFormValid"
          >
            保存
          </el-button>
          <el-button class="cancel-btn" @click="ruleDialogVisible = false">取消</el-button>
        </div>
      </template>
    </el-dialog>

  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { Plus, Edit, Delete, QuestionFilled, Search, ArrowRight, ArrowLeft, ArrowDown, Close } from '@element-plus/icons-vue'
import { ElMessageBox, ElMessage } from 'element-plus'

const activeTab = ref('rules') // Default to 'rules' as per requirement

// --- Pagination State ---
const contactPage = ref(1)
const contactSize = ref(10)
const contactTotal = ref(20)

const groupPage = ref(1)
const groupSize = ref(10)
const groupTotal = ref(20)

const rulesPage = ref(1)
const rulesSize = ref(10)
const rulesTotal = ref(20)

const handleContactSizeChange = (val) => {
  contactSize.value = val
}
const handleContactPageChange = (val) => {
  contactPage.value = val
}

const handleGroupSizeChange = (val) => {
  groupSize.value = val
}
const handleGroupPageChange = (val) => {
  groupPage.value = val
}

const handleRulesSizeChange = (val) => {
  rulesSize.value = val
}
const handleRulesPageChange = (val) => {
  rulesPage.value = val
}

// --- Dialog State ---
const contactDialogVisible = ref(false)
const groupDialogVisible = ref(false)
const ruleDialogVisible = ref(false)

const ruleForm = reactive({
  type: 'device',
  device: {
    content: '',
    level: 'reminder',
    conditions: [
      { metric: '', operator: '', value: '', logic: 'and' },
      { metric: '', operator: '', value: '', logic: '' }
    ],
    triggerCount: '',
    notification: 'on',
    contactGroup: [],
    template: '告警！{project_name} 项目的 {device_name} 设备产生'
  },
  offline: {
    content: '',
    level: 'reminder',
    days: '',
    hours: '',
    notification: 'on',
    contactGroup: [],
    template: '告警！{project_name} 项目的 {device_name} 设备产生'
  }
})

const contactForm = reactive({
  name: '',
  phone: '',
  email: '',
  webhook: ''
})

const groupForm = reactive({
  name: '',
  remark: ''
})

// --- Contact Group Transfer Logic ---
const allContacts = ref([
  { id: 1, name: '官递进' },
  { id: 2, name: '张三' },
  { id: 3, name: '李四' },
  { id: 4, name: '王五' },
  { id: 5, name: '赵六' },
  { id: 6, name: '孙七' },
  { id: 7, name: '周八' }
]) // Mock data source

const finalSelectedContacts = ref([]) // Contacts that are in the right panel
const selectedContactsLeft = ref([]) // Checkbox selection in left panel
const selectedContactsRight = ref([]) // Checkbox selection in right panel

const searchLeft = ref('')
const searchRight = ref('')

const filteredAllContacts = computed(() => {
  // Show contacts that are NOT in finalSelectedContacts and match search
  return allContacts.value.filter(c => 
    !finalSelectedContacts.value.find(fc => fc.id === c.id) && 
    c.name.includes(searchLeft.value)
  )
})

const filteredSelectedContacts = computed(() => {
  // Show contacts that ARE in finalSelectedContacts and match search
  return finalSelectedContacts.value.filter(c => 
    c.name.includes(searchRight.value)
  )
})

const moveToRight = () => {
  const contactsToMove = allContacts.value.filter(c => selectedContactsLeft.value.includes(c.id))
  finalSelectedContacts.value.push(...contactsToMove)
  selectedContactsLeft.value = [] // Clear selection
}

const moveToLeft = () => {
  // Remove contacts from finalSelectedContacts that are in selectedContactsRight
  finalSelectedContacts.value = finalSelectedContacts.value.filter(c => !selectedContactsRight.value.includes(c.id))
  selectedContactsRight.value = [] // Clear selection
}

// --- Rules Logic ---
const rulesList = reactive([
  {
    id: 1,
    name: '温度超限告警',
    type: '设备告警',
    level: '提醒',
    contact: '',
    status: true
  },
  {
    id: 2,
    name: '湿度异常告警',
    type: '离线告警',
    level: '警告',
    contact: '',
    status: true
  },
  {
    id: 3,
    name: '温湿度差值告警',
    type: '设备告警',
    level: '致命',
    contact: '',
    status: true
  },
  {
    id: 4,
    name: '设备离线告警',
    type: '离线告警',
    level: '致命',
    contact: '',
    status: false
  }
])

const getLevelClass = (level) => {
  if (level === '提醒') return 'tag-blue'
  if (level === '警告') return 'tag-orange'
  if (level === '致命') return 'tag-red'
  return ''
}

const handleDeviceSelect = (command) => {
  ElMessage.info(`选择设备: ${command}`)
}

const saveTemplate = () => {
  ElMessage.success('模板保存成功')
}

const addRule = () => {
  // Reset form
  ruleForm.type = 'device'
  ruleForm.device = {
    content: '',
    level: 'reminder',
    conditions: [
      { metric: '', operator: '', value: '', logic: 'and' },
      { metric: '', operator: '', value: '', logic: '' }
    ],
    triggerCount: '',
    notification: 'on',
    contactGroup: '',
    template: '告警！{project_name} 项目的 {device_name} 设备产生'
  }
  ruleForm.offline = {
    content: '',
    level: 'reminder',
    days: '',
    hours: '',
    notification: 'on',
    contactGroup: '',
    template: '告警！{project_name} 项目的 {device_name} 设备产生'
  }
  ruleDialogVisible.value = true
}

const addCondition = () => {
  ruleForm.device.conditions.push({ metric: '', operator: '', value: '', logic: 'and' })
}

const removeCondition = (index) => {
  ruleForm.device.conditions.splice(index, 1)
}

const openGroupSelect = () => {
  ElMessage.info('打开联系人组选择弹窗')
}

const testTemplate = () => {
  ElMessage.success('测试消息已发送')
}

const isRuleFormValid = computed(() => {
  if (ruleForm.type === 'device') {
    return !!ruleForm.device.content
  } else {
    return !!ruleForm.offline.content
  }
})

const submitRule = () => {
  ElMessage.success('新增告警规则成功')
  ruleDialogVisible.value = false
}

const editRule = (row) => {
  ElMessage.info(`修改规则: ${row.name}`)
}

const deleteRule = (row) => {
  ElMessageBox.confirm(
    '确认删除该告警规则吗?',
    '警告',
    {
      confirmButtonText: '确认',
      cancelButtonText: '取消',
      type: 'warning',
    }
  )
    .then(() => {
      ElMessage.success('删除成功')
      // Remove from list logic here
    })
    .catch(() => {})
}

const handleSelectionChange = (val) => {
  console.log('Selection:', val)
}

// --- Handlers ---

const handleAddContact = () => {
  contactForm.name = ''
  contactForm.phone = ''
  contactForm.email = ''
  contactForm.webhook = ''
  contactDialogVisible.value = true
}

const submitContact = () => {
  console.log('Submitting Contact:', contactForm)
  ElMessage.success('新建联系人成功')
  contactDialogVisible.value = false
}

const verifyEmail = () => {
  ElMessage.info('验证邮箱格式...')
}

const testWebhook = () => {
  ElMessage.info('测试 Webhook 连通性...')
}

const handleAddGroup = () => {
  groupForm.name = ''
  groupForm.remark = ''
  finalSelectedContacts.value = []
  selectedContactsLeft.value = []
  selectedContactsRight.value = []
  groupDialogVisible.value = true
}

const submitGroup = () => {
  console.log('Submitting Group:', groupForm, finalSelectedContacts.value)
  ElMessage.success('新建联系人组成功')
  groupDialogVisible.value = false
}

// --- Existing Mock Data & Handlers ---
const contactList = reactive([
  {
    id: 1,
    name: '张三',
    phone: '13811111111',
    email: 'ZS@168.com',
    webhook: '',
    group: '技术组',
    company: '厦门纵行'
  },
  {
    id: 2,
    name: '张三',
    phone: '13811111111',
    email: 'ZS@168.com',
    webhook: '',
    group: '技术组',
    company: '厦门纵行'
  }
])

// Mock Data for Groups
const groupList = reactive([
  {
    id: 1,
    name: '技术组',
    count: 5
  },
  {
    id: 2,
    name: '运维组',
    count: 5
  }
])

const handleEditContact = (row) => {
  console.log('Edit Contact:', row)
  // Reuse dialog for edit logic if needed
}

const handleDeleteContact = (row) => {
  ElMessageBox.confirm(
    '确认删除该联系人吗?',
    '警告',
    {
      confirmButtonText: '确认',
      cancelButtonText: '取消',
      type: 'warning',
    }
  )
    .then(() => {
      ElMessage({
        type: 'success',
        message: '删除成功',
      })
    })
    .catch(() => {})
}

const handleEditGroup = (row) => {
  console.log('Edit Group:', row)
}

const handleDeleteGroup = (row) => {
  ElMessageBox.confirm(
    '确认删除该联系人组吗?',
    '警告',
    {
      confirmButtonText: '确认',
      cancelButtonText: '取消',
      type: 'warning',
    }
  )
    .then(() => {
      ElMessage({
        type: 'success',
        message: '删除成功',
      })
    })
    .catch(() => {})
}
</script>

<style scoped>
/* Level Selector Styles */
.level-selector {
  display: flex;
  gap: 10px;
}

.level-option {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}

.level-option.active {
  border-color: #165DFF;
  background-color: #E8F3FF;
}

.color-block {
  width: 12px;
  height: 12px;
  border-radius: 2px;
}

.color-block.blue {
  background-color: #165DFF;
}

.color-block.orange {
  background-color: #F97316;
}

.color-block.red {
  background-color: #EF4444;
}

/* Trigger Area Styles */
.trigger-area {
  background-color: #F7F8FA;
  padding: 16px;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  border: 1px solid #E5E6EB;
}

/* Existing Styles */
.alarm-settings-page {
  display: flex;
  flex-direction: column;
  gap: 0; 
  background-color: white;
  padding: 15px;
  min-height: 100%;
  box-sizing: border-box;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

.page-header {
  margin-bottom: 15px;
}

.header-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

.tabs-container {
  display: flex;
  background-color: #F3F4F6;
  height: 36px;
  border-bottom: 1px solid #E5E7EB;
  margin-bottom: 20px;
}

.tab-item {
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  cursor: pointer;
  color: #6B7280;
  border-bottom: 2px solid transparent;
}

.tab-item.active {
  color: #111827;
  border-bottom: 2px solid #165DFF;
  font-weight: 500;
}

.tab-content {
  display: flex;
  flex-direction: column;
  gap: 20px; 
}

.placeholder-content {
  padding: 20px;
  color: #6B7280;
  text-align: center;
}

.module-section {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.module-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.module-title {
  font-size: 14px;
  color: #111827;
  font-weight: bold; 
}

.add-btn {
  background-color: #165DFF;
  border-color: #165DFF;
  height: 32px;
  font-size: 14px;
  border-radius: 4px;
}

.table-container {
  border: 1px solid #E5E7EB;
  border-radius: 4px;
}

:deep(.custom-header th.el-table__cell) {
  background-color: #F3F4F6 !important;
  color: #6B7280;
  font-weight: normal;
}

.action-icons {
  display: flex;
  gap: 10px;
}

.action-icon {
  font-size: 16px;
  color: #165DFF;
  cursor: pointer;
}

/* --- New Dialog Styles --- */
:deep(.custom-dialog) {
  border-radius: 8px;
  background-color: white;
  border: 1px solid #D1D5DB;
  box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.15);
}

:deep(.custom-dialog .el-dialog__header) {
  padding: 20px 20px 10px;
  margin: 0;
  border-bottom: none;
}

:deep(.custom-dialog .el-dialog__title) {
  font-size: 16px;
  font-weight: bold;
  color: #111827;
}

:deep(.custom-dialog .el-dialog__headerbtn .el-dialog__close) {
  color: #165DFF;
  font-weight: bold;
}

:deep(.custom-dialog .el-dialog__body) {
  padding: 10px 20px 20px;
}

:deep(.custom-dialog .el-dialog__footer) {
  padding: 0 20px 20px;
  border-top: none;
}

.form-container {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.rule-content {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.form-item {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.form-label {
  font-size: 14px;
  color: #111827;
  text-align: left;
}

.form-label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.required-star {
  color: #EF4444;
}

.dialog-input {
  width: 250px;
}

:deep(.dialog-input .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  height: 32px;
}

:deep(.dialog-input .el-input__inner::placeholder) {
  color: #9CA3AF;
}

.help-icon {
  color: #165DFF;
  cursor: pointer;
}

.input-with-button {
  display: flex;
  align-items: center;
  gap: 10px;
}

.suffix-btn {
  background-color: #E5E7EB; /* Grey-ish default usually */
  border: 1px solid #D1D5DB;
  color: #6B7280;
  border-radius: 4px;
  height: 32px; /* Match input height */
}

.status-tags {
  display: flex;
  gap: 5px;
}

.status-tag {
  font-size: 12px;
}

.status-tag.available {
  color: #111827;
}

.status-tag.unavailable {
  color: #EF4444;
}

/* Dialog Buttons */
.cancel-btn {
  background-color: white;
  border: 1px solid #D1D5DB;
  color: #606266;
  border-radius: 4px;
  width: 80px;
}

.confirm-btn {
  border-radius: 4px;
  width: 80px;
}

.confirm-btn.is-disabled {
  background-color: #9CA3AF !important;
  border-color: #9CA3AF !important;
  color: white !important;
  opacity: 1;
}

.confirm-btn:not(.is-disabled) {
  background-color: #165DFF;
  border-color: #165DFF;
  color: white;
}

/* Transfer Area Styles */
.contact-selection-area {
  margin-top: 10px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.area-title {
  font-size: 14px;
  color: #111827;
}

.transfer-container {
  display: flex;
  align-items: center;
  gap: 10px;
  justify-content: space-between;
}

.transfer-panel {
  width: 200px; /* Adjusted slightly to fit dialog width */
  height: 300px;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
}

.panel-header {
  background-color: #F3F4F6;
  padding: 8px 10px;
  font-size: 12px;
  color: #111827;
  border-bottom: 1px solid #D1D5DB;
}

.search-input {
  margin: 10px;
  width: calc(100% - 20px);
}

:deep(.search-input .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  height: 28px;
}

.contact-list {
  flex: 1;
  overflow-y: auto;
  padding: 0 10px;
}

.contact-item {
  margin-bottom: 8px;
}

.empty-text {
  color: #9CA3AF;
  font-size: 12px;
  text-align: center;
  margin-top: 20px;
}

.transfer-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
  align-items: center;
}

:deep(.transfer-actions .el-button) {
  margin-left: 0 !important;
}

.level-tag {
  display: inline-block;
  padding: 4px 16px;
  border-radius: 12px;
  color: white;
  font-size: 12px;
  line-height: 1.2;
  font-weight: 500;
}

.tag-blue {
  background-color: #165DFF;
}

.tag-orange {
  background-color: #F97316;
}

.tag-red {
  background-color: #EF4444;
}

.rules-content {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.rules-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.left-controls {
  display: flex;
  align-items: center;
  gap: 15px;
}

.right-controls {
  display: flex;
  gap: 10px;
}

/* Rule Dialog Specific Styles */
.dialog-tabs {
  display: flex;
  border-bottom: 1px solid #E5E7EB;
  margin-bottom: 0;
}

.dialog-tab-item {
  padding: 10px 24px;
  font-size: 14px;
  cursor: pointer;
  color: #111827;
  border-bottom: 2px solid transparent;
}

.dialog-tab-item.active {
  background-color: #F3F4F6;
  border-bottom-color: #D1D5DB;
}

.conditions-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.condition-row {
  display: flex;
  align-items: center;
  gap: 8px;
}

.text-label {
  font-size: 14px;
  color: #111827;
}

.trigger-row {
  display: flex;
  align-items: center;
  gap: 10px;
}

.duration-inputs {
  display: flex;
  align-items: center;
  gap: 10px;
}

.sub-label {
  font-size: 12px;
  color: #9CA3AF;
  line-height: 1.5;
}

.text-btn {
  color: #165DFF;
  cursor: pointer;
  font-size: 14px;
}

.save-btn {
  width: 80px;
}

.center-footer {
  display: flex;
  justify-content: center;
  gap: 12px;
}

.action-buttons {
  display: flex;
  justify-content: center;
  gap: 8px;
}
</style>