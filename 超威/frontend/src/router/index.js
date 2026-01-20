import { createRouter, createWebHistory } from 'vue-router'
import Layout from '../views/Layout.vue'
import Login from '../views/Login.vue'
import UserManager from '../views/UserManager.vue'
import DeviceManager from '../views/DeviceManager.vue'
import MaintenanceOrder from '../views/MaintenanceOrder.vue'
import MaintenancePlan from '../views/MaintenancePlan.vue'
import MaintenanceProcess from '../views/MaintenanceProcess.vue'
import ProjectList from '../views/ProjectList.vue'
import DeviceDetail from '../views/DeviceDetail.vue'
import Portal from '../views/Portal.vue'
import DeviceCreate from '../views/DeviceCreate.vue'
import HistoryData from '../views/HistoryData.vue'
import DeviceLedger from '../views/DeviceLedger.vue'
import AlarmList from '../views/AlarmList.vue'
import AlarmSettings from '../views/AlarmSettings.vue'
import DeviceModel from '../views/DeviceModel.vue'
import IndicatorType from '../views/IndicatorType.vue'
import OperationLog from '../views/OperationLog.vue'
import RoleManager from '../views/RoleManager.vue'
import SystemSettings from '../views/SystemSettings.vue'
import CollectionPointConfig from '../views/CollectionPointConfig.vue'

const routes = [{
    path: '/login',
    name: 'Login',
    component: Login
  },
  {
    path: '/portal',
    name: 'Portal',
    component: Portal
  },
  {
    path: '/',
    component: Layout,
    redirect: '/device-management',
    children: [
      {
        path: 'device-management',
        name: 'DeviceManager',
        component: DeviceManager
      },
      {
        path: 'device-overview',
        name: 'DeviceOverview',
        component: () => import('../views/DeviceOverview.vue')
      },
      {
        path: 'device-create',
        name: 'DeviceCreate',
        component: DeviceCreate
      },
      {
        path: 'device-lifecycle-detail/:deviceCode',
        name: 'DeviceLifecycleDetail',
        component: () => import('../views/DeviceLifecycleDetail.vue'),
        props: true
      },
      {
        path: 'device-detail',
        name: 'DeviceDetail',
        component: DeviceDetail
      },
      {
        path: 'user-manager',
        name: 'UserManager',
        component: UserManager
      },
      // Device Management
      { path: 'collection-point-settings', component: CollectionPointConfig },
      { path: 'history-data', component: HistoryData },
      { path: 'device-ledger', component: DeviceLedger },
      
      // Maintenance Management
      {
        path: 'maintenance-order',
        name: 'MaintenanceOrder',
        component: MaintenanceOrder
       },
       {
         path: 'maintenance-plan',
         name: 'MaintenancePlan',
         component: MaintenancePlan
       },
       {
         path: 'maintenance-process',
         name: 'MaintenanceProcess',
         component: MaintenanceProcess
       },
       
       // Alarm Management
      { path: 'alarm-list', component: AlarmList },
      { path: 'alarm-settings', component: AlarmSettings },
      { path: 'current-alarm', component: AlarmList },
      { path: 'history-alarm', component: AlarmList },
      { path: 'alarm-rules', component: AlarmSettings },
      { path: 'alarm-push', component: AlarmSettings },
      
      // System Settings
      { path: 'project-list', name: 'ProjectList', component: ProjectList },
      { path: 'device-type', component: DeviceModel },
      { path: 'indicator-type', component: IndicatorType },
      
      // System Management
      { path: 'role-manager', component: RoleManager },
      { path: 'operation-log', component: OperationLog },
      { path: 'system-settings', component: SystemSettings }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('user')
  const currentProjectId = localStorage.getItem('currentProjectId')
  
  if (to.path !== '/login' && !isAuthenticated) {
    next('/login')
  } else if (isAuthenticated && to.path !== '/login' && to.path !== '/portal' && !currentProjectId) {
    next('/portal')
  } else {
    next()
  }
})

export default router
