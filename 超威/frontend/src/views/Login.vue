<template>
  <div class="login-container">
    <el-card class="login-card">
      <template #header>
        <div class="login-header">
          <h2>超威云图</h2>
        </div>
      </template>
      <el-form :model="loginForm" ref="loginFormRef" label-width="0px">
        <el-form-item prop="username">
          <el-input v-model="loginForm.username" placeholder="登录名 (admin)" prefix-icon="User" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input v-model="loginForm.password" type="password" placeholder="密码 (123)" prefix-icon="Lock" show-password />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" class="login-button" @click="handleLogin" :loading="loading">登录</el-button>
        </el-form-item>
      </el-form>
      <div class="login-tips">
        <p>默认账号: admin / 123</p>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const router = useRouter()
const loginForm = ref({
  username: '',
  password: ''
})
const loading = ref(false)

const handleLogin = async () => {
  if (!loginForm.value.username || !loginForm.value.password) {
    ElMessage.warning('请输入登录名和密码')
    return
  }
  
  loading.value = true
  
  try {
    const res = await axios.post('/api/users/login', {
      loginName: loginForm.value.username,
      password: loginForm.value.password
    })
    
    if (res.status === 200) {
      ElMessage.success('登录成功')
      localStorage.setItem('user', JSON.stringify(res.data))
      router.push('/portal')
    }
  } catch (error) {
    if (error.response && (error.response.status === 401 || error.response.status === 403)) {
      ElMessage.error('用户名或密码错误')
    } else {
      ElMessage.error('登录服务连接失败')
      console.error(error)
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-container {
  height: 100vh;
  width: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #0a1929;
  background-image: linear-gradient(135deg, #0a1929 0%, #16222a 100%);
}

.login-card {
  width: 400px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.login-header h2 {
  text-align: center;
  margin: 0;
  color: #333;
  font-weight: 600;
}

.login-button {
  width: 100%;
  padding: 20px 0;
  font-size: 16px;
}

.login-tips {
  text-align: center;
  font-size: 12px;
  color: #999;
  margin-top: 10px;
}
</style>
