I will build the "Super Micro Device Intelligent Operation and Maintenance Platform" (超微设备智能运维平台) with a **Vue 3 + Element Plus** frontend and a **Spring Boot** backend.

### Project Structure
- `frontend/`: Vue 3, Vite, Element Plus, Axios, Vue Router.
- `backend/`: Spring Boot, Spring Web, MyBatis-Plus (or JPA), MySQL Driver.
- `sql/`: Database initialization scripts.

### Implementation Steps

#### 1. Frontend Setup (Vue 3)
- **Initialize Project**: Create a Vite project with Vue 3.
- **Install Dependencies**: `element-plus` (UI components), `sass`, `vue-router`, `axios`.
- **Layout Implementation**:
  - **Header**: Dark blue background (#0a1929), Project selector, User profile.
  - **Sidebar**: Light gray (#f5f7fa), Accordion menu with icons (Device, Maintenance, Alarm, etc.).
  - **Main Content**: Router view container.
- **Pages**:
  - **Login Page**: A clean, simple login form.
  - **Device Management Page**:
    - **Search Bar**: Device Name, Status, Type, Model inputs.
    - **Toolbar**: Batch Import/Export, New Device button.
    - **Table**: Custom styling for "Status" (Green/Gray badges), "Alarm" text colors, and Operation buttons.
    - **Mock Data**: Implement 10 mock records directly in the frontend state initially for immediate preview, while also preparing the API connection.

#### 2. Backend Setup (Spring Boot)
- **Initialize Project**: Generate a standard Spring Boot application.
- **Database Model**:
  - Create `Device` entity (id, code, name, type, model, alarm_level, location, power, flow, status).
- **API Development**:
  - `GET /api/devices`: Return the list of devices (supports filtering).
  - `POST /api/devices`: Create new device.
- **Mock Data**: Create a SQL script (`data.sql`) to insert the 10 required mock records into MySQL.

#### 3. Integration & Verification
- Configure frontend proxy to talk to the backend.
- Verify the "Device Management" page matches the specific design requirements (colors, layout, fonts).

*Assumption: I will proceed with Vue 3 as the primary frontend framework. If you specifically require React or a micro-frontend setup, please let me know.*
