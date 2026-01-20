<template>
  <div class="history-data-page">
    <!-- Page Header -->
    <div class="page-title">历史数据</div>

    <!-- 1. Top Tabs Navigation -->
    <header class="page-tabs">
      <div 
        v-for="tab in tabs" 
        :key="tab.value" 
        class="tab-item" 
        :class="{ active: currentTab === tab.value }"
        @click="currentTab = tab.value"
      >
        {{ tab.label }}
      </div>
    </header>

    <div class="main-content">
      <!-- TREND TAB CONTENT -->
      <div v-if="currentTab === 'trend'" class="content-wrapper trend-layout">
        <!-- 2. Left Side: Filter & Indicators -->
        <aside class="left-panel">
          <!-- Filter Dropdowns -->
          <div class="filter-section">
            <el-select 
              v-model="trendFilters.device" 
              placeholder="选择设备" 
              class="custom-select"
              popper-class="blue-select-dropdown"
              clearable
            >
              <template #prefix>
                 <el-icon class="select-icon"><Monitor /></el-icon>
              </template>
              <el-option label="1# 鼓风机" value="1# 鼓风机" />
              <el-option label="2# 循环泵" value="2# 循环泵" />
            </el-select>
            
            <el-select 
              v-model="trendFilters.point" 
              placeholder="选择采集点" 
              class="custom-select"
              filterable
              remote
              clearable
              :remote-method="filterPoints"
              :loading="loadingPoints"
            >
              <el-option 
                v-for="item in pointOptions" 
                :key="item.value" 
                :label="item.label" 
                :value="item.value" 
              />
            </el-select>
          </div>

          <!-- Indicator Cards -->
          <div class="indicator-section" v-if="trendFilters.device && trendFilters.point">
            <div class="section-title">指标</div>
            <div class="indicator-list">
              <div 
                v-for="(item, index) in indicators" 
                :key="index" 
                class="indicator-card"
              >
                <div class="card-header">
                  <span class="card-label">{{ item.label }}</span>
                  <el-checkbox v-model="item.selected" @change="handleIndicatorChange(item)" />
                </div>
                <div class="card-value">{{ item.value }}</div>
                <div v-if="item.threshold" class="card-threshold">{{ item.threshold }}</div>
                <div class="card-time">{{ item.updateTime }}</div>
              </div>
            </div>
          </div>
        </aside>

        <!-- 3. Right Side: Chart Area -->
        <main class="right-panel">
          <!-- Top Action Bar -->
          <div class="chart-action-bar">
            <div class="action-left">
              <el-button type="primary" class="compare-btn">
                对比指标 ({{ selectedCount }})
              </el-button>
            </div>
            <div class="action-right">
              <span class="clear-btn" @click="clearSelection">清除选择</span>
              
              <div class="time-range-group">
                <button 
                  v-for="range in timeRanges" 
                  :key="range" 
                  class="time-btn"
                  :class="{ active: currentTimeRange === range }"
                  @click="handleTimeRangeClick(range)"
                >
                  {{ range }}
                </button>
              </div>
              
              <el-button type="primary" class="export-btn">导出</el-button>
            </div>
          </div>

          <!-- Line Chart Area -->
          <div class="chart-container" ref="chartRef"></div>
        </main>
      </div>

      <!-- POWER TAB CONTENT -->
      <div v-if="currentTab === 'power'" class="content-wrapper power-layout">
        <!-- Top Stats Bar -->
        <div class="power-stats-bar">
          <span v-for="(stat, index) in powerStats" :key="index" class="stat-item">{{ stat }}</span>
        </div>

        <div class="power-main-body">
          <!-- Left: Device List -->
          <aside class="power-left-panel">
            <div class="section-title">设备列表</div>
            <div class="device-card-list">
              <div v-for="(device, index) in powerDevices" :key="index" class="device-card">
                <div class="device-info">
                  <div class="device-type">{{ device.type }}</div>
                  <div class="device-name">{{ device.name }}</div>
                  <div class="device-code">{{ device.code }}</div>
                  <div class="device-time">安装时间：{{ device.installTime }}</div>
                </div>
                <div class="device-check">
                  <el-checkbox v-model="device.selected" />
                </div>
              </div>
            </div>
          </aside>

          <!-- Right: Power Chart -->
          <main class="power-right-panel">
            <!-- Top Action Bar -->
            <div class="chart-action-bar">
              <div class="action-left">
                <el-button type="primary" class="select-device-btn">
                  选择设备 ({{ selectedPowerDeviceCount }})
                </el-button>
              </div>
              <div class="action-right">
                <span class="clear-btn" @click="clearPowerSelection">清除选择</span>

                <div class="time-range-group">
                  <button 
                    v-for="range in powerTimeRanges" 
                    :key="range" 
                    class="time-btn"
                    :class="{ active: currentPowerTimeRange === range }"
                    @click="handleTimeRangeClick(range, 'power')"
                  >
                    {{ range }}
                  </button>
                </div>

                <div class="granularity-group">
                  <button 
                    v-for="g in powerGranularities" 
                    :key="g" 
                    class="time-btn"
                    :class="{ active: currentPowerGranularity === g }"
                    @click="currentPowerGranularity = g"
                  >
                    {{ g }}
                  </button>
                </div>

                <el-button type="primary" class="export-btn">导出</el-button>
              </div>
            </div>

            <!-- Chart Section -->
             <div class="chart-section-title">耗电量数据趋势</div>
            <div class="chart-container" ref="powerChartRef"></div>
          </main>
        </div>
      </div>
      <!-- REPORT TAB CONTENT -->
      <div v-if="currentTab === 'report'" class="content-wrapper report-layout">
        <!-- 1. Filter Section -->
        <div class="report-filter-section">
          <!-- Dropdowns -->
          <div class="filter-group">
            <el-select 
              v-model="reportFilter.device" 
              placeholder="选择设备" 
              class="custom-select"
              popper-class="blue-select-dropdown"
              clearable
            >
              <template #prefix>
                 <el-icon class="select-icon"><Monitor /></el-icon>
              </template>
              <el-option label="1# 鼓风机" value="1# 鼓风机" />
              <el-option label="2# 循环泵" value="2# 循环泵" />
            </el-select>
            
            <el-select 
              v-model="reportFilter.point" 
              placeholder="选择采集点" 
              class="custom-select"
              filterable
              remote
              clearable
              :remote-method="filterPoints"
              :loading="loadingPoints"
            >
              <el-option 
                v-for="item in pointOptions" 
                :key="item.value" 
                :label="item.label" 
                :value="item.value" 
              />
            </el-select>
          </div>
          
          <!-- Action Buttons -->
          <div class="filter-actions">
            <div class="refresh-btn">
               <el-icon><Refresh /></el-icon>
            </div>
            <el-button type="primary" class="query-btn" @click="handleQuery">查询</el-button>
          </div>
        </div>

        <!-- 2. Batch Action Section -->
        <div class="batch-action-section">
          <el-button class="batch-btn">
             <el-icon><Download /></el-icon> 批量导出（4）
          </el-button>
        </div>

        <!-- 3. Data Table Section -->
        <div class="report-table-section">
          <el-table :data="reportData" style="width: 100%; height: 100%;" class="custom-table" header-row-class-name="custom-header">
             <el-table-column type="selection" width="55" align="center" />
             <el-table-column prop="code" label="设备编号" align="center">
               <template #default="scope">
                 <span class="link-text">{{ scope.row.code }}</span>
               </template>
             </el-table-column>
             <el-table-column prop="name" label="设备名称" align="center">
                <template #default="scope">
                  <span>{{ scope.row.name }}</span>
                </template>
             </el-table-column>
             <el-table-column prop="point" label="所属采集点" align="center" />
             <el-table-column prop="rawData" label="原始数据" show-overflow-tooltip />
             <el-table-column prop="time" label="上报时间" align="center" />
             <el-table-column prop="result" label="解析结果">
                <template #default="scope">
                  <span :class="{'error-text': scope.row.status === 'error'}">{{ scope.row.result }}</span>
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
    </div>
    <!-- Custom Date Range Dialog -->
    <el-dialog
      v-model="customDateDialogVisible"
      title="选择时间范围"
      width="400px"
      :close-on-click-modal="false"
    >
      <div style="display: flex; justify-content: center; align-items: center; padding: 20px 0;">
        <el-date-picker
          v-model="customDateRange"
          type="daterange"
          range-separator="至"
          start-placeholder="开始日期"
          end-placeholder="结束日期"
          value-format="YYYY-MM-DD"
          :clearable="false"
        />
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="customDateDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="confirmCustomDate">确认</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, watch, nextTick } from 'vue'
import * as echarts from 'echarts'
import { Refresh, Download, Lock, Monitor } from '@element-plus/icons-vue'

// 1. Tabs Logic
const currentTab = ref('trend')
const tabs = [
  { label: '指标趋势', value: 'trend' },
  { label: '设备耗电量', value: 'power' },
  { label: '上报历史', value: 'report' }
]

// 2. Left Panel Logic
const trendFilters = reactive({
  device: '',
  point: ''
})

const loadingPoints = ref(false)

// 模拟所有采集点数据
const allPoints = [
  { value: 'point1', label: '1# 鼓风机 - 进气温度' },
  { value: 'point2', label: '1# 鼓风机 - 出气压力' },
  { value: 'point3', label: '2# 循环泵 - 转速' },
  { value: 'point4', label: '2# 循环泵 - 流量' },
  { value: 'point5', label: '3# 鼓风机 - 电机温度' },
  { value: 'point6', label: '3# 鼓风机 - 振动值' },
  { value: 'point7', label: '空压机 - 排气压力' },
  { value: 'point8', label: '冷却塔 - 进水温度' }
]

const pointOptions = ref([...allPoints])

const filterPoints = (query) => {
  if (query) {
    // 实时同步过滤，无需等待，避免清空闪烁
    pointOptions.value = allPoints.filter(item => {
      return item.label.toLowerCase().includes(query.toLowerCase())
    })
  } else {
    pointOptions.value = [...allPoints]
  }
}

const indicators = ref([])

const selectedTrendSeries = ref([])

const selectedCount = computed(() => selectedTrendSeries.value.length)

// Watch Device Change: Clear Chart
watch(() => trendFilters.device, () => {
  selectedTrendSeries.value = []
  indicators.value = []
  trendFilters.point = ''
  updateChart()
})

// Watch Point Change: Update Indicators List (keep chart selection)
watch(() => trendFilters.point, (newVal) => {
  if (!newVal) return
  
  // Mock fetch indicators
  const currentPointLabel = pointOptions.value.find(p => p.value === newVal)?.label || '未命名采集点'
  const mockIndicators = [
    { label: '温度', value: (20 + Math.random() * 80).toFixed(1) + '°C', threshold: '阈值: <85°C' },
    { label: '压力', value: (1 + Math.random() * 10).toFixed(1) + ' MPa', threshold: '阈值: <10MPa' },
    { label: '流速', value: (Math.random() * 5).toFixed(1) + ' m/s', threshold: '' }
  ]
  
  // Sync selection state with current chart series
  indicators.value = mockIndicators.map(ind => {
    const key = `${trendFilters.device}-${newVal}-${ind.label}`
    const isSelected = selectedTrendSeries.value.some(s => s.key === key)
    return {
      ...ind,
      updateTime: '刚刚',
      selected: isSelected
    }
  })
})

const handleIndicatorChange = (item) => {
  if (!trendFilters.device || !trendFilters.point) return
  
  const pointLabel = pointOptions.value.find(p => p.value === trendFilters.point)?.label || trendFilters.point
  const key = `${trendFilters.device}-${trendFilters.point}-${item.label}`
  
  if (item.selected) {
    // Add to series
    const labels = generateTimeLabels(currentTimeRange.value, trendCustomRange.value)
    const count = labels.length
    const data = Array.from({ length: count }, () => Math.floor(Math.random() * 100))
    selectedTrendSeries.value.push({
      key,
      name: `${pointLabel} - ${item.label}`,
      type: 'line',
      smooth: true,
      data: data
    })
  } else {
    // Remove from series
    selectedTrendSeries.value = selectedTrendSeries.value.filter(s => s.key !== key)
  }
  
  updateChart()
}

const clearSelection = () => {
  selectedTrendSeries.value = []
  indicators.value.forEach(i => i.selected = false)
  updateChart()
}

// 3. Right Panel Logic
const timeRanges = ['30 天', '半年', '一年', '自定义']
const currentTimeRange = ref('30 天')
const customDateDialogVisible = ref(false)
const customDateRange = ref([])
const trendCustomRange = ref([])
const powerCustomRange = ref([])
const customDateTarget = ref('trend') // 'trend' or 'power'

const handleTimeRangeClick = (range, type = 'trend') => {
  if (range === '自定义') {
    customDateTarget.value = type
    customDateDialogVisible.value = true
    
    const targetRange = type === 'trend' ? trendCustomRange.value : powerCustomRange.value
    if (targetRange.length === 2) {
      customDateRange.value = [...targetRange]
    } else {
      customDateRange.value = []
    }
  } else {
    if (type === 'trend') {
      currentTimeRange.value = range
    } else {
      currentPowerTimeRange.value = range
    }
  }
}

const confirmCustomDate = () => {
  if (!customDateRange.value || customDateRange.value.length !== 2) {
    return
  }
  
  if (customDateTarget.value === 'trend') {
    trendCustomRange.value = [...customDateRange.value]
    currentTimeRange.value = '自定义'
    updateChartDataAndAxis()
  } else {
    powerCustomRange.value = [...customDateRange.value]
    currentPowerTimeRange.value = '自定义'
    updatePowerChartDataAndAxis()
  }
  
  customDateDialogVisible.value = false
}

// Helper to update chart data and axis (extracted logic from watcher)
const updateChartDataAndAxis = () => {
  const labels = generateTimeLabels(currentTimeRange.value, trendCustomRange.value)
  const count = labels.length
  
  // Regenerate data for existing series to match new time range
  selectedTrendSeries.value.forEach(series => {
    series.data = Array.from({ length: count }, () => Math.floor(Math.random() * 100))
  })

  updateChart()
}

const generateTimeLabels = (range, customRange = []) => {
  const labels = []
  const today = new Date()
  
  if (range === '30 天') {
    for (let i = 29; i >= 0; i--) {
      const date = new Date(today)
      date.setDate(today.getDate() - i)
      const month = String(date.getMonth() + 1).padStart(2, '0')
      const day = String(date.getDate()).padStart(2, '0')
      labels.push(`${month}-${day}`)
    }
  } else if (range === '半年') {
    for (let i = 5; i >= 0; i--) {
      const date = new Date(today)
      date.setMonth(today.getMonth() - i)
      const year = date.getFullYear()
      const month = String(date.getMonth() + 1).padStart(2, '0')
      labels.push(`${year}-${month}`)
    }
  } else if (range === '一年') {
    for (let i = 11; i >= 0; i--) {
      const date = new Date(today)
      date.setMonth(today.getMonth() - i)
      const year = date.getFullYear()
      const month = String(date.getMonth() + 1).padStart(2, '0')
      labels.push(`${year}-${month}`)
    }
  } else if (range === '自定义') {
    if (customRange.length === 2) {
      const start = new Date(customRange[0])
      const end = new Date(customRange[1])
      const diffTime = Math.abs(end - start)
      const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24)) + 1 // +1 to include both start and end

      // Strategy:
      // <= 1 day: Show hours (e.g. 00:00 - 23:00 or every few hours)
      // <= 60 days: Show days (MM-DD)
      // > 60 days: Show months (YYYY-MM)
      
      if (diffDays <= 1) {
         // Show hours for a single day (or 24h span)
         for (let i = 0; i < 24; i++) {
           const h = String(i).padStart(2, '0')
           labels.push(`${h}:00`)
         }
      } else if (diffDays <= 60) {
        // Daily
        for (let i = 0; i < diffDays; i++) {
          const date = new Date(start)
          date.setDate(start.getDate() + i)
          const month = String(date.getMonth() + 1).padStart(2, '0')
          const day = String(date.getDate()).padStart(2, '0')
          labels.push(`${month}-${day}`)
        }
      } else {
        // Monthly
        let current = new Date(start)
        current.setDate(1) 
        
        while (current <= end) {
           const year = current.getFullYear()
           const month = String(current.getMonth() + 1).padStart(2, '0')
           labels.push(`${year}-${month}`)
           current.setMonth(current.getMonth() + 1)
        }
      }
    }
  } else {
     // Default fallback
     for (let i = 6; i >= 0; i--) {
      const date = new Date(today)
      date.setDate(today.getDate() - i)
      const month = String(date.getMonth() + 1).padStart(2, '0')
      const day = String(date.getDate()).padStart(2, '0')
      labels.push(`${month}-${day}`)
    }
  }
  return labels
}

// Watch Time Range Change: Update Chart X-Axis
watch(currentTimeRange, () => {
  updateChartDataAndAxis()
})

const chartRef = ref(null)
let myChart = null

const initChart = () => {
  if (!chartRef.value) return
  
  if (myChart) {
    myChart.dispose()
  }
  myChart = echarts.init(chartRef.value)
  
  const option = {
    tooltip: {
      trigger: 'axis',
      backgroundColor: '#fff',
      borderColor: '#ccc',
      borderWidth: 1,
      textStyle: {
        color: '#333'
      },
      formatter: function (params) {
        let res = `<div>${params[0].axisValue}</div>`
        params.forEach(param => {
          res += `<div>${param.seriesName}: ${param.value}</div>`
        })
        return res
      }
    },
    legend: {
      bottom: 0,
      data: []
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: generateTimeLabels(currentTimeRange.value, trendCustomRange.value),
      axisLine: {
        lineStyle: {
          color: '#999'
        }
      }
    },
    yAxis: {
      type: 'value',
      name: '数值',
      axisLine: { show: true }
    },
    series: []
  }

  myChart.setOption(option)
}

const updateChart = () => {
  if (!myChart) return
  
  // Create base option structure
  const option = {
    tooltip: {
      trigger: 'axis',
      backgroundColor: '#fff',
      borderColor: '#ccc',
      borderWidth: 1,
      textStyle: {
        color: '#333'
      },
      formatter: function (params) {
        let res = `<div>${params[0].axisValue}</div>`
        params.forEach(param => {
          res += `<div>${param.seriesName}: ${param.value}</div>`
        })
        return res
      }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: generateTimeLabels(currentTimeRange.value, trendCustomRange.value),
      axisLine: {
        lineStyle: {
          color: '#999'
        }
      }
    },
    yAxis: {
      type: 'value',
      name: '数值',
      axisLine: { show: true }
    },
    legend: {
      data: selectedTrendSeries.value.map(s => s.name),
      bottom: 0
    },
    series: selectedTrendSeries.value
  }
  
  // Use notMerge: true to completely replace the previous option
  myChart.setOption(option, true)
}

// 4. Power Tab Logic
const powerStats = [
  '当月总耗电量：1200 千瓦时',
  '上月总耗电量：1100 千瓦时',
  '当月同比：+30%',
  '上月同比：+30%'
]

const powerDevices = reactive([
  { 
    type: '风机', 
    name: '1# 鼓风机', 
    code: 'SP-123', 
    installTime: '2020-10-10', 
    selected: true,
    data: [120, 132, 101, 134, 90, 230],
    color: '#5470C6',
    lineStyleType: 'solid'
  },
  { 
    type: '水泵', 
    name: '2# 循环泵', 
    code: 'SP-124', 
    installTime: '2021-05-20', 
    selected: true,
    data: [220, 182, 191, 234, 290, 330],
    color: '#91CC75',
    lineStyleType: 'dashed'
  },
  { 
    type: '风机', 
    name: '3# 鼓风机', 
    code: 'SP-125', 
    installTime: '2022-01-15', 
    selected: true,
    data: [150, 232, 201, 154, 190, 330],
    color: '#EE6666',
    lineStyleType: 'dotted'
  }
])

const selectedPowerDeviceCount = computed(() => powerDevices.filter(d => d.selected).length)

const clearPowerSelection = () => {
  powerDevices.forEach(d => d.selected = false)
}

const powerTimeRanges = ['30 天', '半年', '一年', '自定义']
const currentPowerTimeRange = ref('30 天')
const powerGranularities = ['小时', '天', '月']
const currentPowerGranularity = ref('小时')

const powerChartRef = ref(null)
let powerChartInstance = null

// Helper to update power chart data and axis
const updatePowerChartDataAndAxis = () => {
  const labels = generateTimeLabels(currentPowerTimeRange.value, powerCustomRange.value)
  const count = labels.length
  
  // Update mock data for power devices to match new X-axis length
  powerDevices.forEach(d => {
    // Generate random data matching the length
    d.data = Array.from({ length: count }, () => Math.floor(Math.random() * 300))
  })

  updatePowerChart()
}

// Watch Power Time Range Change
watch(currentPowerTimeRange, () => {
  updatePowerChartDataAndAxis()
})

const updatePowerChart = () => {
  if (!powerChartRef.value) return

  if (powerChartInstance) {
    powerChartInstance.dispose()
  }
  powerChartInstance = echarts.init(powerChartRef.value)

  const selectedDevices = powerDevices.filter(d => d.selected)
  
  // Ensure we have correct data length if it's first load or mismatched
  // (Though updatePowerChartDataAndAxis should handle it, on initial load or re-selection we might need this check)
  // For simplicity, let's rely on data being updated. 
  // But wait, initially powerDevices has hardcoded data of length 6.
  // We should regenerate it on mount or initial load if we want it to match '30 天'.
  
  const series = selectedDevices.map(d => ({
    name: d.name,
    type: 'line',
    data: d.data,
    smooth: true,
    itemStyle: { color: d.color },
    lineStyle: { type: d.lineStyleType }
  }))
  
  const legendData = selectedDevices.map(d => d.name)

  const option = {
    tooltip: {
      trigger: 'axis',
      backgroundColor: '#fff',
      borderColor: '#ccc',
      borderWidth: 1,
      textStyle: { color: '#333' },
      formatter: function (params) {
        let res = `<div>${params[0].axisValue}</div>`
        params.forEach(param => {
          res += `<div>${param.seriesName}: ${param.value} kWh</div>`
        })
        return res
      }
    },
    legend: {
      bottom: 0,
      data: legendData
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: generateTimeLabels(currentPowerTimeRange.value, powerCustomRange.value),
      axisLine: { lineStyle: { color: '#999' } }
    },
    yAxis: {
      type: 'value',
      name: '耗电量 (kWh)',
      axisLine: { show: true }
    },
    series: series
  }

  powerChartInstance.setOption(option, true)
}

watch(powerDevices, () => {
  updatePowerChart()
}, { deep: true })

// 5. Report Tab Logic
const reportFilter = reactive({
  device: ''
})

const reportData = reactive([
  {
    code: 'DC-001',
    name: 'xxxx 设备',
    point: 'ZETA-000001',
    rawData: '{"aaa":123,"bbb":123,"ccc":123,"ddd":1234}',
    time: '2020-10-10 10:10:10',
    result: '电流：xxx，电压：xxx',
    status: 'normal'
  },
  {
    code: 'DC-001',
    name: '',
    point: 'ZETA-000002',
    rawData: '',
    time: '',
    result: '格式异常，无法解析',
    status: 'error'
  },
  {
    code: 'DC-001',
    name: '',
    point: 'ZETA-000003',
    rawData: '',
    time: '',
    result: '',
    status: 'normal'
  }
])

// Pagination Logic
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(100)

const handleSizeChange = (val) => {
  console.log(`${val} items per page`)
}

const handleCurrentChange = (val) => {
  console.log(`current page: ${val}`)
}

watch(currentTab, (newVal) => {
  nextTick(() => {
    if (newVal === 'trend') {
      initChart()
    } else if (newVal === 'power') {
      // 切换到耗电量Tab时，默认选中所有设备
      powerDevices.forEach(d => d.selected = true)
      // Force update to ensure data matches current time range
      updatePowerChartDataAndAxis()
    }
  })
})

onMounted(() => {
  nextTick(() => {
    if (currentTab.value === 'trend') {
      initChart()
    } else if (currentTab.value === 'power') {
      updatePowerChartDataAndAxis()
    }
    window.addEventListener('resize', () => {
      myChart?.resize()
      powerChartInstance?.resize()
    })
  })
})

</script>

<style scoped>
.history-data-page {
  height: 100%;
  display: flex;
  flex-direction: column;
  background-color: #fff;
  padding: 15px;
  box-sizing: border-box;
  gap: 15px;
}

.page-title {
  font-size: 18px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 0;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

/* 1. Page Header */
.page-header {
  display: flex;
  align-items: center;
}

.header-title {
  font-size: 18px;
  font-weight: bold;
  color: #111827;
}

/* 2. Page Tabs */
.page-tabs {
  display: flex;
  background-color: #F3F4F6;
  border-bottom: none;
  width: fit-content;
  border-radius: 4px;
}

.tab-item {
  padding: 8px 24px;
  font-size: 14px;
  color: #111827;
  cursor: pointer;
  background-color: transparent;
  transition: all 0.3s;
  border-radius: 4px;
}

.tab-item.active {
  background-color: #D1D5DB;
  font-weight: bold;
}

/* Main Content */
.main-content {
  flex: 1;
  display: flex;
  overflow: hidden;
  position: relative;
}

.content-wrapper {
  flex: 1;
  display: flex;
  width: 100%;
  height: 100%;
}

.trend-layout {
  flex-direction: row;
}

.power-layout {
  flex-direction: column;
}

/* 2. Left Panel */
.left-panel {
  width: 25%;
  min-width: 250px;
  border-right: 1px solid #165DFF; /* Blue Border as requested */
  display: flex;
  flex-direction: column;
  background-color: white;
}

.filter-section {
  padding: 15px;
  display: flex;
  flex-direction: row; /* Horizontal layout */
  gap: 10px;
  border-bottom: 1px solid #E5E7EB;
}

.custom-select {
  flex: 1; /* Equal width */
  min-width: 0; /* Allow shrinking */
}

.filter-btn {
  background-color: #165DFF;
  color: white;
  height: 36px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 15px;
  border-radius: 4px;
  font-size: 14px;
  cursor: pointer;
}

.indicator-section {
  flex: 1;
  padding: 15px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.section-title {
  font-size: 14px;
  font-weight: bold;
  color: #111827;
}

.indicator-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.indicator-card {
  background-color: #F3F4F6;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  padding: 10px;
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-label {
  font-size: 14px; /* Default size for label? User didn't specify, assuming regular */
  color: #111827;
}

.card-value {
  font-size: 16px;
  font-weight: bold;
  color: #111827;
}

.card-threshold, .card-time {
  font-size: 12px;
  color: #6B7280;
}

/* 3. Right Panel */
.right-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  padding: 15px;
  background-color: white;
}

.chart-action-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.action-left {
  display: flex;
  align-items: center;
}

.compare-btn {
  background-color: #165DFF;
  border: none;
  font-size: 14px;
  height: 32px;
}

.action-right {
  display: flex;
  align-items: center;
  gap: 15px;
}

.selection-hint {
  font-size: 12px;
  color: #6B7280;
}

.clear-btn {
  font-size: 12px;
  color: #165DFF;
  cursor: pointer;
}

.time-range-group {
  display: flex;
  background-color: #F3F4F6;
  border-radius: 4px;
  padding: 2px;
}

.time-btn {
  background: none;
  border: none;
  padding: 4px 12px;
  font-size: 12px;
  color: #111827;
  cursor: pointer;
  border-radius: 2px;
}

.time-btn.active {
  background-color: white; /* Highlight active */
  box-shadow: 0 1px 2px rgba(0,0,0,0.1);
}

.export-btn {
  background-color: #165DFF;
  border: none;
  height: 32px;
  font-size: 14px;
  border-radius: 4px;
}

.chart-container {
  flex: 1;
  width: 100%;
  min-height: 400px;
}

/* Power Tab Specifics */
.power-stats-bar {
  display: flex;
  justify-content: flex-end;
  gap: 15px;
  padding: 10px 24px;
  background-color: white;
  border-bottom: 1px solid #E5E7EB;
}

.stat-item {
  font-size: 12px;
  color: #6B7280;
}

.power-main-body {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.power-left-panel {
  width: 25%;
  min-width: 250px;
  border-right: 1px solid #165DFF;
  display: flex;
  flex-direction: column;
  background-color: white;
  padding: 15px;
  gap: 15px;
}

.device-card-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  overflow-y: auto;
}

.device-card {
  background-color: #F3F4F6;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  padding: 10px;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}

.device-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.device-type, .device-code, .device-time {
  font-size: 12px;
  color: #6B7280;
}

.device-name {
  font-size: 14px;
  font-weight: bold;
  color: #111827;
}

.power-right-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  padding: 15px;
  background-color: white;
}

.select-device-btn {
  background-color: #165DFF;
  border: none;
  font-size: 14px;
}

.granularity-group {
  display: flex;
  background-color: #F3F4F6;
  border-radius: 4px;
  padding: 2px;
}

.chart-section-title {
  font-size: 14px;
  font-weight: bold;
  color: #111827;
  margin-bottom: 10px;
}

/* Report Tab Specifics */
.report-layout {
  flex-direction: column;
  padding: 15px;
  gap: 15px;
  background-color: white;
}

.report-filter-section {
  border: 1px solid #E5E7EB;
  padding: 15px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-radius: 4px;
}

.filter-group {
  display: flex;
  gap: 15px;
}

.custom-select {
  width: 200px;
}

:deep(.custom-select .el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #D1D5DB;
  border-radius: 4px;
  height: 32px;
}

.filter-actions {
  display: flex;
  gap: 10px;
  align-items: center;
}

.refresh-btn {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background-color: #F3F4F6;
  display: flex;
  justify-content: center;
  align-items: center;
  cursor: pointer;
  color: #6B7280;
}

.query-btn {
  height: 32px;
  /* Removed manual color */
  border-radius: 4px;
  font-size: 14px;
}

.batch-action-section {
  display: flex;
  gap: 10px;
}

.batch-btn {
  background-color: #9CA3AF;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 14px;
  height: 32px;
  display: flex;
  align-items: center;
  gap: 5px;
}

.report-table-section {
  border: 1px solid #E5E7EB;
  /* flex: 1; */
  overflow: hidden;
  display: flex;
  flex-direction: column;
  border-radius: 4px;
}

:deep(.custom-header th.el-table__cell) {
  background-color: #F3F4F6 !important;
  color: #6B7280;
  font-weight: normal;
  height: 48px;
}

:deep(.el-table__row) {
  height: 48px;
}

.link-text {
  color: #165DFF;
  cursor: pointer;
  text-decoration: none;
}

.yellow-tag {
  background-color: #FCD34D;
  color: #111827;
  font-size: 12px;
  padding: 0 4px;
  border-radius: 2px;
  margin-left: 5px;
}

.error-text {
  color: #EF4444;
}

.cell-content-wrapper {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
}

.text-ellipsis {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  flex: 1;
  margin-right: 8px;
}

.detail-content {
  white-space: pre-wrap;
  word-break: break-all;
  max-height: 400px;
  overflow-y: auto;
  padding: 10px;
  background-color: #F3F4F6;
  border-radius: 4px;
  font-family: monospace;
}
</style>