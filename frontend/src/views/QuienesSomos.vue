<template>
  <div class="dashboard-container">
    <!-- Sidebar -->
    <Sidebar />
    
    <!-- Main Content Area -->
    <div class="main-content">
      <!-- Header -->
      <header class="dashboard-header">
        <div class="header-content">
          <div class="header-spacer"></div>
          
          <!-- Title Centered -->
          <h1 class="header-title">¿Quienes Somos?</h1>
          
          <!-- User Menu -->
          <div class="header-user">
            <div class="user-info-wrapper">
              <div class="user-avatar">
                <i class="pi pi-user"></i>
              </div>
              <div class="user-details">
                <span class="user-name">{{ userName }}</span>
                <span class="user-role">{{ userRole }}</span>
              </div>
              <button class="user-menu-toggle" @click="toggleUserMenu">
                <i class="pi pi-chevron-down"></i>
              </button>
            </div>
          </div>
        </div>
        
        <!-- User Dropdown Menu -->
        <Menu ref="userMenuRef" :model="userMenuItems" :popup="true" />
      </header>

      <!-- Main Content -->
      <main class="dashboard-main">
        <h2 class="page-title">Gestionar "¿Quiénes Somos?"</h2>

        <div class="form-container">
          <!-- Misión Field -->
          <div class="form-field">
            <label class="field-label">Misión</label>
            <Textarea 
              v-model="formData.mision"
              rows="3"
              placeholder="Fomentar el desarrollo del baloncesto..."
              class="w-full"
            />
          </div>

          <!-- Visión Field -->
          <div class="form-field">
            <label class="field-label">Visión</label>
            <Textarea 
              v-model="formData.vision"
              rows="3"
              placeholder="Ser la organización líder de arbitraje..."
              class="w-full"
            />
          </div>

          <!-- Dynamic Sections -->
          <div 
            v-for="(section, index) in formData.dynamicSections" 
            :key="index"
            class="dynamic-section"
          >
            <div class="form-field">
              <label class="field-label">{{ section.title || 'Nuevo Título' }}</label>
              <Textarea 
                v-model="section.content"
                rows="3"
                class="w-full"
              />
            </div>
          </div>

          <!-- New Section Fields -->
          <div class="form-field">
            <label class="field-label">Nuevo Título</label>
            <InputText 
              v-model="newSection.title"
              placeholder="Ej: Valores"
              class="w-full"
            />
          </div>

          <div class="form-field">
            <label class="field-label">Contenido</label>
            <Textarea 
              v-model="newSection.content"
              rows="5"
              class="w-full"
            />
          </div>

          <!-- Action Buttons -->
          <div class="action-buttons">
            <Button 
              label="Añadir Sección de Texto" 
              icon="pi pi-plus"
              class="action-btn"
              @click="addTextSection"
            />
            <Button 
              label="Añadir Imagen" 
              icon="pi pi-image"
              class="action-btn"
              @click="addImage"
            />
          </div>

          <!-- Save Button -->
          <Button 
            label="Guardar Cambios" 
            class="save-btn"
            @click="saveChanges"
          />
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import Sidebar from '@/components/Sidebar.vue'
import Menu from 'primevue/menu'
import InputText from 'primevue/inputtext'
import Textarea from 'primevue/textarea'
import Button from 'primevue/button'

const router = useRouter()

// User data
const userName = ref('Alejandro Jarillo')
const userRole = ref('Administrador')

// User menu
const userMenuRef = ref()
const userMenuItems = ref([
  {
    label: 'Mi Perfil',
    icon: 'pi pi-user',
    command: () => {
      router.push('/profile')
    }
  },
  {
    separator: true
  },
  {
    label: 'Cerrar Sesión',
    icon: 'pi pi-sign-out',
    command: () => {
      handleLogout()
    }
  }
])

// Form data
const formData = ref({
  mision: 'Fomentar el desarrollo del baloncesto...',
  vision: 'Ser la organización líder de arbitraje...',
  dynamicSections: []
})

const newSection = ref({
  title: '',
  content: ''
})

// Methods
const toggleUserMenu = (event) => {
  userMenuRef.value.toggle(event)
}

const handleLogout = () => {
  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('user')
  router.push('/login')
}

const addTextSection = () => {
  if (newSection.value.title && newSection.value.content) {
    formData.value.dynamicSections.push({
      title: newSection.value.title,
      content: newSection.value.content
    })
    newSection.value = { title: '', content: '' }
  }
}

const addImage = () => {
  console.log('Añadir imagen')
  // TODO: Implement image upload
}

const saveChanges = () => {
  console.log('Guardando cambios:', formData.value)
  // TODO: Implement save to backend
}

// Load user data from localStorage
onMounted(() => {
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  if (user.name) {
    userName.value = user.name
  }
  if (user.role) {
    userRole.value = user.role
  }
})
</script>

<style scoped>
.dashboard-container {
  min-height: 100vh;
  background-color: #f3f4f6;
  display: flex;
  width: 100%;
  position: relative;
}

.main-content {
  margin-left: 250px;
  flex: 1;
  width: calc(100% - 250px);
  display: flex;
  flex-direction: column;
  background-color: #f3f4f6;
}

/* Header Styles */
.dashboard-header {
  background: white;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 50;
}

.header-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 2rem;
}

.header-spacer {
  flex: 1;
}

.header-title {
  flex: 1;
  text-align: center;
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  letter-spacing: 0.05em;
}

.header-user {
  flex: 1;
  display: flex;
  justify-content: flex-end;
}

.user-info-wrapper {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.user-avatar {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: #1f2937;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 1.25rem;
  cursor: pointer;
  transition: background-color 0.2s;
}

.user-avatar:hover {
  background: #374151;
}

.user-details {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.user-name {
  font-size: 0.875rem;
  font-weight: 600;
  color: #1f2937;
}

.user-role {
  font-size: 0.75rem;
  color: #6b7280;
}

.user-menu-toggle {
  background: transparent;
  border: none;
  color: #6b7280;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 50%;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-menu-toggle:hover {
  background: #f3f4f6;
  color: #1f2937;
}

/* Main Content Styles */
.dashboard-main {
  padding: 2rem;
  flex: 1;
  background: white;
  min-height: calc(100vh - 72px);
}

.page-title {
  font-size: 1.875rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 2rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid #e5e7eb;
}

/* Form Styles */
.form-container {
  max-width: 1200px;
}

.form-field {
  margin-bottom: 1.5rem;
}

.field-label {
  display: block;
  font-size: 0.875rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.form-field :deep(.p-inputtext),
.form-field :deep(.p-inputtextarea) {
  width: 100%;
  border: 1px solid #d1d5db;
  border-radius: 0.375rem;
  padding: 0.625rem;
  font-size: 0.875rem;
  transition: all 0.2s;
}

.form-field :deep(.p-inputtext:focus),
.form-field :deep(.p-inputtextarea:focus) {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
  outline: none;
}

.form-field :deep(.p-inputtextarea) {
  resize: vertical;
  min-height: 80px;
}

.dynamic-section {
  margin-top: 1.5rem;
}

/* Action Buttons */
.action-buttons {
  display: flex;
  gap: 1rem;
  margin-top: 2rem;
  margin-bottom: 2rem;
}

.action-btn {
  background: #4b5563;
  border-color: #4b5563;
  color: white;
  padding: 0.625rem 1.25rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.action-btn:hover {
  background: #374151;
  border-color: #374151;
}

.action-btn :deep(.p-button-icon) {
  font-size: 1rem;
}

/* Save Button */
.save-btn {
  width: 100%;
  background: #3b82f6;
  border-color: #3b82f6;
  color: white;
  padding: 0.875rem;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 0.375rem;
  transition: all 0.2s;
  margin-top: 1rem;
}

.save-btn:hover {
  background: #2563eb;
  border-color: #2563eb;
}

@media (max-width: 1024px) {
  .main-content {
    margin-left: 0;
  }
  
  .action-buttons {
    flex-direction: column;
  }
}
</style>
