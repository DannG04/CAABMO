<template>
  <div class="login-container">
    <!-- Card de Login -->
    <div class="login-card">
      <!-- Logo y Título -->
      <div class="logo-section">
        <img src="@/assets/Logo.png" alt="CAABMO Logo" class="logo-image" />
        <h1 class="brand-title">CAABMO</h1>
        <h2 class="login-title">INICIO DE SESIÓN</h2>
      </div>

      <!-- Formulario -->
      <form @submit.prevent="handleLogin" class="login-form">
        <div class="form-group">
          <label class="form-label">Usuario</label>
          <input 
            v-model="credentials.username" 
            type="text"
            placeholder="Usuario"
            class="form-input"
            :class="{'input-error': errors.username}"
          />
          <small v-if="errors.username" class="error-message">{{ errors.username }}</small>
        </div>

        <div class="form-group">
          <label class="form-label">Contraseña</label>
          <input 
            v-model="credentials.password" 
            :type="showPassword ? 'text' : 'password'"
            placeholder="Contraseña"
            class="form-input"
            :class="{'input-error': errors.password}"
          />
          <small v-if="errors.password" class="error-message">{{ errors.password }}</small>
        </div>

        <button
          type="submit" 
          :disabled="loading"
          class="submit-button"
        >
          <span v-if="!loading">ACCEDER</span>
          <i v-else class="pi pi-spin pi-spinner"></i>
        </button>
      </form>

      <!-- Mensaje de error -->
      <div v-if="loginError" class="error-alert">
        <p>{{ loginError }}</p>
      </div>

      <!-- Enlace de recuperación -->
      <div class="forgot-password">
        <a href="#">¿Olvidaste tu contraseña?</a>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { authService } from '@/services/api'

const router = useRouter()

const credentials = ref({
  username: '',
  password: ''
})

const errors = ref({
  username: '',
  password: ''
})

const loading = ref(false)
const loginError = ref('')
const showPassword = ref(false)

const validateForm = () => {
  errors.value = { username: '', password: '' }
  let isValid = true

  if (!credentials.value.username) {
    errors.value.username = 'El usuario es requerido'
    isValid = false
  }

  if (!credentials.value.password) {
    errors.value.password = 'La contraseña es requerida'
    isValid = false
  }

  return isValid
}

const handleLogin = async () => {
  loginError.value = ''
  
  if (!validateForm()) {
    return
  }

  loading.value = true

  try {
    const response = await authService.login(credentials.value.username, credentials.value.password)
    
    // Guardar datos en localStorage
    localStorage.setItem('isAuthenticated', 'true')
    localStorage.setItem('token', response.token)
    localStorage.setItem('user', JSON.stringify({
      id: response.user.id,
      name: response.user.full_name,
      username: response.user.username,
      role: response.user.role
    }))
    
    router.push('/dashboard')
  } catch (error) {
    if (error.response) {
      loginError.value = error.response.data.detail || 'Usuario o contraseña incorrectos'
    } else {
      loginError.value = 'Error al conectar con el servidor'
    }
    console.error('Error en login:', error)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-container {
  position: fixed;
  top: 0;
  left: 0;
  min-height: 100vh;
  width: 100vw;
  display: flex;
  align-items: center;
  justify-content: center;
  background-image: url('@/assets/fondo_login.jpg');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.login-card {
  width: 100%;
  max-width: 450px;
  background: rgba(30, 41, 59, 0.95);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 48px 40px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
}

.logo-section {
  text-align: center;
  margin-bottom: 40px;
}

.logo-image {
  width: 90px;
  height: 90px;
  margin-bottom: 16px;
  object-fit: cover;
  border-radius: 50%;
  filter: drop-shadow(0 4px 20px rgba(239, 68, 68, 0.4));
}

.brand-title {
  font-size: 32px;
  font-weight: 700;
  color: white;
  margin: 0 0 8px 0;
  letter-spacing: 2px;
}

.login-title {
  font-size: 14px;
  font-weight: 400;
  color: rgba(255, 255, 255, 0.8);
  margin: 0;
  letter-spacing: 0.5px;
}

.login-form {
  margin-bottom: 24px;
}

.form-group {
  margin-bottom: 24px;
}

.form-label {
  display: block;
  font-size: 12px;
  color: rgba(255, 255, 255, 0.5);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.form-input {
  width: 100%;
  padding: 14px 16px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 8px;
  color: white;
  font-size: 15px;
  outline: none;
  transition: all 0.3s ease;
}

.form-input::placeholder {
  color: rgba(255, 255, 255, 0.4);
}

.form-input:focus {
  background: rgba(255, 255, 255, 0.12);
  border-color: rgba(239, 68, 68, 0.5);
}

.form-input.input-error {
  border-color: #ef4444;
}

.error-message {
  display: block;
  color: #f87171;
  font-size: 12px;
  margin-top: 6px;
}

.submit-button {
  width: 100%;
  padding: 14px;
  background: #ef4444;
  color: white;
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 1px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  margin-top: 32px;
}

.submit-button:hover:not(:disabled) {
  background: #dc2626;
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(239, 68, 68, 0.4);
}

.submit-button:active:not(:disabled) {
  transform: translateY(0);
}

.submit-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.error-alert {
  background: rgba(239, 68, 68, 0.1);
  border: 1px solid rgba(239, 68, 68, 0.3);
  border-radius: 8px;
  padding: 12px;
  margin-bottom: 16px;
}

.error-alert p {
  color: #f87171;
  font-size: 13px;
  margin: 0;
  text-align: center;
}

.forgot-password {
  text-align: center;
  margin-top: 20px;
}

.forgot-password a {
  color: rgba(255, 255, 255, 0.7);
  font-size: 13px;
  text-decoration: underline;
  transition: color 0.3s ease;
}

.forgot-password a:hover {
  color: white;
}
</style>