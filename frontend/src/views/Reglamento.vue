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
          <h1 class="header-title">Gestión de Reglamentos</h1>
          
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
        <h2 class="page-title">Gestionar Reglamento</h2>

        <!-- Reglamentos Actuales -->
        <div class="reglamentos-section">
          <h3 class="section-title">Reglamentos Actuales</h3>
          
          <div class="reglamentos-list">
            <div 
              v-for="reglamento in reglamentos" 
              :key="reglamento.id"
              class="reglamento-item"
            >
              <span class="reglamento-name">{{ reglamento.name }}</span>
              <div class="reglamento-actions">
                <Button 
                  label="Ver" 
                  icon="pi pi-eye"
                  class="btn-view"
                  @click="viewReglamento(reglamento)"
                />
                <Button 
                  label="Reemplazar" 
                  icon="pi pi-refresh"
                  class="btn-replace"
                  @click="replaceReglamento(reglamento)"
                />
                <Button 
                  label="Eliminar" 
                  icon="pi pi-trash"
                  class="btn-delete"
                  @click="deleteReglamento(reglamento)"
                />
              </div>
            </div>
          </div>
        </div>

        <!-- Subir Nuevo Documento -->
        <div class="upload-section">
          <h3 class="section-title">Subir Nuevo Documento</h3>
          
          <div class="upload-form">
            <div class="form-row">
              <div class="form-group">
                <label class="field-label">Título del Documento</label>
                <InputText 
                  v-model="newDocument.title"
                  class="w-full"
                  placeholder=""
                />
              </div>

              <div class="form-group">
                <label class="field-label">Archivo</label>
                <div class="file-upload-wrapper">
                  <FileUpload
                    mode="basic"
                    :auto="false"
                    accept=".pdf,.doc,.docx"
                    :maxFileSize="10000000"
                    @select="onFileSelect"
                    chooseLabel="Seleccionar archivo"
                    class="custom-file-upload"
                  />
                  <span class="file-status">{{ fileStatus }}</span>
                </div>
              </div>
            </div>

            <Button 
              label="Subir" 
              icon="pi pi-upload"
              class="btn-upload"
              @click="uploadDocument"
            />
          </div>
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
import Button from 'primevue/button'
import FileUpload from 'primevue/fileupload'
import { resourcesService } from '@/services/api'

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

// Reglamentos data
const reglamentos = ref([])
const loading = ref(false)

// New document data
const newDocument = ref({
  title: '',
  file: null
})

const fileStatus = ref('Ningun archivo seleccionado')

// Methods
const toggleUserMenu = (event) => {
  userMenuRef.value.toggle(event)
}

const handleLogout = () => {
  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('user')
  localStorage.removeItem('token')
  router.push('/login')
}

const loadReglamentos = async () => {
  loading.value = true
  try {
    const resources = await resourcesService.getResources()
    reglamentos.value = resources
      .filter(r => r.type === 'reglamento')
      .map(r => ({
        id: r.id,
        name: r.title,
        fileUrl: r.file_url
      }))
  } catch (error) {
    console.error('Error al cargar reglamentos:', error)
    alert('Error al cargar reglamentos')
  } finally {
    loading.value = false
  }
}

const viewReglamento = (reglamento) => {
  // Construir URL del archivo
  const fileUrl = `http://localhost:8000/${reglamento.fileUrl}`
  
  // Verificar la extensión del archivo
  const fileName = reglamento.fileUrl.toLowerCase()
  
  if (fileName.endsWith('.pdf')) {
    // PDFs se pueden abrir directamente en el navegador
    window.open(fileUrl, '_blank')
  } else if (fileName.endsWith('.doc') || fileName.endsWith('.docx')) {
    // Para archivos de Word, usar Google Docs Viewer
    const viewerUrl = `https://docs.google.com/viewer?url=${encodeURIComponent(fileUrl)}&embedded=true`
    window.open(viewerUrl, '_blank')
  } else {
    // Para otros tipos, intentar descargar
    window.open(fileUrl, '_blank')
  }
}

const replaceReglamento = async (reglamento) => {
  const input = document.createElement('input')
  input.type = 'file'
  input.accept = '.pdf,.doc,.docx'
  input.onchange = async (e) => {
    const file = e.target.files[0]
    if (file) {
      try {
        await resourcesService.replaceResource(reglamento.id, file)
        alert('Reglamento reemplazado exitosamente')
        await loadReglamentos()
      } catch (error) {
        console.error('Error al reemplazar reglamento:', error)
        alert(error.response?.data?.detail || 'Error al reemplazar reglamento')
      }
    }
  }
  input.click()
}

const deleteReglamento = async (reglamento) => {
  if (confirm(`¿Está seguro que desea eliminar "${reglamento.name}"?`)) {
    try {
      await resourcesService.deleteResource(reglamento.id)
      alert('Reglamento eliminado exitosamente')
      await loadReglamentos()
    } catch (error) {
      console.error('Error al eliminar reglamento:', error)
      alert('Error al eliminar reglamento')
    }
  }
}

const onFileSelect = (event) => {
  const file = event.files[0]
  if (file) {
    newDocument.value.file = file
    fileStatus.value = file.name
  }
}

const uploadDocument = async () => {
  if (!newDocument.value.title || !newDocument.value.file) {
    alert('Por favor complete todos los campos')
    return
  }
  
  try {
    await resourcesService.uploadResource(
      newDocument.value.title,
      'reglamento',
      newDocument.value.file
    )
    alert('Reglamento subido exitosamente')
    
    // Reset form
    newDocument.value = { title: '', file: null }
    fileStatus.value = 'Ningun archivo seleccionado'
    
    await loadReglamentos()
  } catch (error) {
    console.error('Error al subir reglamento:', error)
    alert(error.response?.data?.detail || 'Error al subir reglamento')
  }
}

// Load user data from localStorage
onMounted(async () => {
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  if (user.name) {
    userName.value = user.name
  }
  if (user.role) {
    userRole.value = user.role === 'admin' ? 'Administrador' : 'Árbitro'
  }
  await loadReglamentos()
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

/* Reglamentos Section */
.reglamentos-section {
  margin-bottom: 3rem;
}

.section-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 1.5rem;
}

.reglamentos-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.reglamento-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 0;
  border-bottom: 1px solid #e5e7eb;
}

.reglamento-name {
  font-size: 1rem;
  color: #1f2937;
  font-weight: 400;
}

.reglamento-actions {
  display: flex;
  gap: 0.75rem;
}

.btn-view {
  background: #10b981;
  border-color: #10b981;
  color: white;
  padding: 0.5rem 1rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.btn-view:hover {
  background: #059669;
  border-color: #059669;
}

.btn-replace {
  background: #3b82f6;
  border-color: #3b82f6;
  color: white;
  padding: 0.5rem 1rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.btn-replace:hover {
  background: #2563eb;
  border-color: #2563eb;
}

.btn-delete {
  background: #ef4444;
  border-color: #ef4444;
  color: white;
  padding: 0.5rem 1rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.btn-delete:hover {
  background: #dc2626;
  border-color: #dc2626;
}

/* Upload Section */
.upload-section {
  padding-top: 2rem;
}

.upload-form {
  max-width: 1200px;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  margin-bottom: 2rem;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.field-label {
  display: block;
  font-size: 0.875rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.form-group :deep(.p-inputtext) {
  width: 100%;
  border: 1px solid #d1d5db;
  border-radius: 0.375rem;
  padding: 0.625rem;
  font-size: 0.875rem;
  transition: all 0.2s;
}

.form-group :deep(.p-inputtext:focus) {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
  outline: none;
}

.file-upload-wrapper {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.custom-file-upload :deep(.p-button) {
  background: #4b5563;
  border-color: #4b5563;
  color: white;
  padding: 0.625rem 1rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
}

.custom-file-upload :deep(.p-button:hover) {
  background: #374151;
  border-color: #374151;
}

.file-status {
  font-size: 0.875rem;
  color: #6b7280;
}

.btn-upload {
  background: #3b82f6;
  border-color: #3b82f6;
  color: white;
  padding: 0.625rem 1.5rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.btn-upload:hover {
  background: #2563eb;
  border-color: #2563eb;
}

@media (max-width: 1024px) {
  .main-content {
    margin-left: 0;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .reglamento-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
}
</style>
