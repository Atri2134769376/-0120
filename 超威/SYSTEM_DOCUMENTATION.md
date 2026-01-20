# 超威设备维护管理系统 - 系统代码说明文档

## 1. 系统概览 (System Overview)

本系统是一个基于 **Spring Boot** (后端) 和 **Vue 3** (前端) 的前后端分离架构的设备维护管理平台。主要用于管理工业设备的生命周期、监控状态、维护告警以及项目和用户管理。

### 核心技术栈
- **后端**: Java 17, Spring Boot 3.2.0, MyBatis 3.0.3, MySQL
- **前端**: Vue 3, Vite, Element Plus, Pinia, ECharts, Axios
- **数据库**: MySQL 8.0

---

## 2. 后端设计 (Backend Design)

### 2.1 技术架构
后端采用标准的 Spring Boot 分层架构：
- **Controller 层**: 处理 HTTP 请求，进行参数校验和响应封装。
- **Service 层**: 包含核心业务逻辑。
- **Mapper (DAO) 层**: 使用 MyBatis 与数据库交互。
- **Entity 层**: 定义数据库实体对象。

### 2.2 目录结构 (`backend/src/main/java/com/chaowei/device`)
```
com.chaowei.device
├── controller      # 控制器层
│   ├── DeviceController.java    # 设备管理接口
│   ├── ProjectController.java   # 项目管理接口
│   ├── UserController.java      # 用户管理接口
│   └── EmailController.java     # 邮件服务接口
├── service         # 业务逻辑层
│   └── EmailService.java        # 邮件发送服务
├── mapper          # 数据访问层
│   └── ProjectMapper.java       # 项目数据映射
├── entity          # 实体类
│   ├── Device.java              # 设备实体
│   ├── Project.java             # 项目实体
│   └── User.java                # 用户实体
└── DeviceApplication.java       # 启动入口类
```

### 2.3 核心模块说明

#### 设备管理 (Device)
- **实体**: `Device` (对应 `device` 表)
- **功能**: 提供设备的增删改查，监控设备状态（在线/离线）、告警信息、功率流量等实时数据。

#### 项目管理 (Project)
- **实体**: `Project` (对应 `sys_project` 表)
- **功能**: 管理不同厂区或站点的项目信息，包含项目位置、封面图及状态。

#### 用户管理 (User)
- **实体**: `User` (对应 `sys_user` 表)
- **功能**: 系统用户的登录认证及基本信息管理，支持关联项目。

---

## 3. 前端设计 (Frontend Design)

### 3.1 技术架构
前端基于 **Vue 3** 全家桶构建，使用 **Vite** 作为构建工具，**Element Plus** 作为 UI 组件库。
- **状态管理**: 使用 **Pinia** (`store/system.js`) 管理全局状态。
- **路由管理**: 使用 **Vue Router** (`router/index.js`) 管理页面跳转。
- **数据交互**: 使用 **Axios** 封装 HTTP 请求。
- **图表展示**: 使用 **ECharts** 展示设备统计数据。

### 3.2 目录结构 (`frontend/src`)
```
src
├── assets          # 静态资源
├── components      # 公共组件
│   └── HelloWorld.vue
├── router          # 路由配置
│   └── index.js    # 定义路由规则
├── store           # 状态管理 (Pinia)
│   └── system.js   # 系统级状态
├── styles          # 全局样式
│   ├── style.css
│   └── theme.css   # 主题样式
├── views           # 页面视图
│   ├── Login.vue             # 登录页
│   ├── Portal.vue            # 系统门户/首页
│   ├── DeviceManager.vue     # 设备管理列表
│   ├── DeviceDetail.vue      # 设备详情
│   ├── DeviceCreate.vue      # 新增设备
│   ├── AlarmList.vue         # 告警列表
│   ├── ProjectList.vue       # 项目列表
│   ├── UserManager.vue       # 用户管理
│   ├── Layout.vue            # 通用布局框架
│   └── ... (其他业务视图)
├── App.vue         # 根组件
└── main.js         # 入口文件
```

### 3.3 关键页面功能
- **Portal.vue**: 系统首页，展示项目概览和关键指标。
- **DeviceManager.vue**: 设备列表页，支持筛选、搜索和查看设备状态。
- **DeviceDetail.vue**: 设备详情页，展示设备详细参数和历史趋势。
- **AlarmList.vue**: 告警中心，处理设备告警信息。

---

## 4. 数据库设计 (Database Design)

数据库名称: `chaowei_device`

### 4.1 设备表 (`device`)
存储所有工业设备的基础信息和实时状态。
| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| id | BIGINT | 主键 |
| code | VARCHAR(50) | 设备编号 (如: DC-001) |
| name | VARCHAR(100) | 设备名称 |
| type | VARCHAR(50) | 设备类型 (风机, 泵机等) |
| status | VARCHAR(20) | 状态 (在线, 离线, 未知) |
| alarm | VARCHAR(100) | 当前告警信息 |

### 4.2 用户表 (`sys_user`)
存储系统操作员和管理员信息。
| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| id | BIGINT | 主键 |
| login_name | VARCHAR(50) | 登录账号 |
| password | VARCHAR(100) | 密码 |
| user_name | VARCHAR(50) | 真实姓名 |
| project | VARCHAR(100) | 所属项目 |

### 4.3 项目表 (`sys_project`)
存储各个项目站点的基础信息。
| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| id | BIGINT | 主键 |
| name | VARCHAR(100) | 项目名称 |
| code | VARCHAR(50) | 项目代码 |
| location | VARCHAR(100) | 地理位置 |

---

## 5. 环境搭建与运行 (Setup & Run)

### 前置要求
- JDK 17+
- Node.js 16+
- MySQL 8.0+

### 后端启动
1. 导入 `sql/init.sql` 到 MySQL 数据库。
2. 修改 `backend/src/main/resources/application.properties` 中的数据库配置（用户名/密码）。
3. 进入 `backend` 目录，运行：
   ```bash
   mvn spring-boot:run
   ```

### 前端启动
1. 进入 `frontend` 目录。
2. 安装依赖：
   ```bash
   npm install
   ```
3. 启动开发服务器：
   ```bash
   npm run dev
   ```
4. 访问: `http://localhost:5173` (默认端口)
