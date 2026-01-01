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
          <h1 class="header-title">Gestionar Contenido</h1>
          
          <!-- User Menu -->
          <div class="header-user">
            <div class="user-info-wrapper">
              <div class="user-avatar" @click="toggleUserMenu">
                <img v-if="userProfile?.profile_image" :src="`http://localhost:8000/${userProfile.profile_image}`" alt="Profile" />
                <i v-else class="pi pi-user"></i>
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
        <!-- Misión y Visión Section -->
        <div class="mission-vision-section">
          <h2 class="section-subtitle">Misión y Visión</h2>
          <div class="mission-vision-container">
            <div class="form-field">
              <label class="field-label">Misión</label>
              <Textarea 
                v-model="missionVision.mission" 
                rows="4"
                placeholder="Ingresa la misión de CAABMO..."
                class="w-full"
              />
            </div>

            <div class="form-field">
              <label class="field-label">Visión</label>
              <Textarea 
                v-model="missionVision.vision" 
                rows="4"
                placeholder="Ingresa la visión de CAABMO..."
                class="w-full"
              />
            </div>

            <Button 
              label="Guardar Misión y Visión" 
              icon="pi pi-save" 
              @click="saveMissionVision" 
              :loading="savingMV"
              class="save-mv-btn"
            />
          </div>
        </div>

        <!-- Forum Sections -->
        <div class="page-header">
          <h2 class="page-title">Modificar Foro</h2>
          <Button 
            label="Nueva Publicación" 
            icon="pi pi-plus" 
            @click="openNewDialog" 
            class="add-btn"
          />
        </div>

        <!-- Sections Table -->
        <div class="data-table-container">
          <DataTable 
            :value="sections" 
            :loading="loading"
            showGridlines
            stripedRows
            class="custom-datatable"
          >
            <Column field="id" header="ID" style="width: 80px"></Column>
            <Column field="title" header="Título"></Column>
            <Column field="content" header="Contenido" style="max-width: 300px">
              <template #body="slotProps">
                <div class="content-preview">{{ slotProps.data.content }}</div>
              </template>
            </Column>
            <Column field="image_url" header="Imagen" style="width: 120px">
              <template #body="slotProps">
                <img 
                  v-if="slotProps.data.image_url" 
                  :src="`http://localhost:8000/${slotProps.data.image_url}`" 
                  alt="Section image"
                  class="section-image-preview"
                />
                <span v-else class="no-image">Sin imagen</span>
              </template>
            </Column>
            <Column field="order" header="Orden" style="width: 100px"></Column>
            <Column field="is_active" header="Estado" style="width: 120px">
              <template #body="slotProps">
                <Tag 
                  :value="slotProps.data.is_active ? 'Activo' : 'Inactivo'" 
                  :severity="slotProps.data.is_active ? 'success' : 'danger'"
                />
              </template>
            </Column>
            <Column header="Acciones" style="width: 180px">
              <template #body="slotProps">
                <div class="action-buttons">
                  <Button 
                    icon="pi pi-pencil" 
                    class="p-button-rounded p-button-text" 
                    @click="editSection(slotProps.data)"
                  />
                  <Button 
                    icon="pi pi-trash" 
                    class="p-button-rounded p-button-text p-button-danger" 
                    @click="confirmDelete(slotProps.data)"
                  />
                </div>
              </template>
            </Column>
          </DataTable>
        </div>

        <!-- Dialog for Create/Edit -->
        <Dialog 
          v-model:visible="dialogVisible" 
          :header="editingSection ? 'Editar Publicación' : 'Nueva Publicación'"
          :modal="true"
          :closable="true"
          :style="{ width: '600px' }"
        >
          <div class="dialog-content">
            <div class="form-field">
              <label class="field-label">Título *</label>
              <InputText 
                v-model="formData.title" 
                placeholder="Ej: Nuestra Misión"
                class="w-full"
              />
            </div>

            <div class="form-field">
              <label class="field-label">Contenido *</label>
              <Textarea 
                v-model="formData.content" 
                rows="5"
                placeholder="Describe esta sección..."
                class="w-full"
              />
            </div>

            <div class="form-field">
              <label class="field-label">Orden</label>
              <InputNumber 
                v-model="formData.order" 
                :min="0"
                class="w-full"
              />
            </div>

            <div class="form-field">
              <label class="field-label">Imagen</label>
              <FileUpload 
                mode="basic"
                accept="image/*"
                :maxFileSize="5000000"
                @select="onFileSelect"
                :auto="false"
                chooseLabel="Seleccionar Imagen"
              />
              <img 
                v-if="imagePreview" 
                :src="imagePreview" 
                alt="Preview"
                class="image-preview"
              />
            </div>

            <div class="form-field">
              <div class="checkbox-wrapper">
                <Checkbox v-model="formData.is_active" binary inputId="is_active" />
                <label for="is_active" class="checkbox-label">Sección activa</label>
              </div>
            </div>
          </div>

          <template #footer>
            <Button label="Cancelar" icon="pi pi-times" @click="dialogVisible = false" class="p-button-text" />
            <Button 
              :label="editingSection ? 'Actualizar' : 'Crear'" 
              icon="pi pi-check" 
              @click="saveSection" 
              :loading="saving"
            />
          </template>
        </Dialog>

        <!-- Delete Confirmation Dialog -->
        <Dialog 
          v-model:visible="deleteDialogVisible" 
          header="Confirmar Eliminación"
          :modal="true"
          :closable="true"
          :style="{ width: '400px' }"
        >
          <p>¿Estás seguro de que deseas eliminar esta sección?</p>
          <template #footer>
            <Button label="Cancelar" icon="pi pi-times" @click="deleteDialogVisible = false" class="p-button-text" />
            <Button 
              label="Eliminar" 
              icon="pi pi-trash" 
              @click="deleteSection" 
              class="p-button-danger"
              :loading="deleting"
            />
          </template>
        </Dialog>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useToast } from 'primevue/usetoast'
import axios from 'axios'
import Sidebar from '@/components/Sidebar.vue'
import Menu from 'primevue/menu'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Button from 'primevue/button'
import Dialog from 'primevue/dialog'
import InputText from 'primevue/inputtext'
import Textarea from 'primevue/textarea'
import InputNumber from 'primevue/inputnumber'
import FileUpload from 'primevue/fileupload'
import Checkbox from 'primevue/checkbox'
import Tag from 'primevue/tag'

const router = useRouter()
const toast = useToast()

// User data
const userName = ref('Alejandro Jarillo')
const userRole = ref('Administrador')
const userProfile = ref(null)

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

// Data
const sections = ref([])
const loading = ref(false)
const dialogVisible = ref(false)
const deleteDialogVisible = ref(false)
const editingSection = ref(null)
const sectionToDelete = ref(null)
const saving = ref(false)
const deleting = ref(false)
const selectedFile = ref(null)
const imagePreview = ref(null)
const savingMV = ref(false)

// Mission and Vision data
const missionVision = ref({
  mission: 'Formar y certificar árbitros y anotadores de baloncesto de alto nivel en Miahuatlán, Oaxaca, promoviendo los valores del deporte, la ética profesional y el respeto por las reglas del juego. Trabajamos para garantizar que cada partido sea arbitrado con profesionalismo e imparcialidad.',
  vision: 'Ser reconocidos como el cuerpo de árbitros y anotadores de baloncesto líder en Oaxaca, distinguiéndonos por la excelencia en la formación de nuestros miembros, el uso de tecnología en la capacitación y la promoción de los más altos estándares de arbitraje a nivel regional y nacional.'
})

// Form data
const formData = ref({
  title: '',
  content: '',
  order: 0,
  is_active: true
})

// API Base URL
const API_URL = 'http://localhost:8000'

// Methods
const toggleUserMenu = (event) => {
  userMenuRef.value.toggle(event)
}

const handleLogout = () => {
  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('user')
  router.push('/login')
}

// Load sections from API
const loadSections = async () => {
  loading.value = true
  try {
    const response = await axios.get(`${API_URL}/about/admin`)
    sections.value = response.data
  } catch (error) {
    console.error('Error loading sections:', error)
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'No se pudieron cargar las secciones',
      life: 3000
    })
  } finally {
    loading.value = false
  }
}

// Save Mission and Vision
const saveMissionVision = async () => {
  savingMV.value = true
  try {
    // Guardar en localStorage por ahora
    localStorage.setItem('caabmo_mission', missionVision.value.mission)
    localStorage.setItem('caabmo_vision', missionVision.value.vision)
    
    toast.add({
      severity: 'success',
      summary: 'Guardado',
      detail: 'Misión y Visión actualizadas exitosamente',
      life: 3000
    })
  } catch (error) {
    console.error('Error saving mission/vision:', error)
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'No se pudo guardar la información',
      life: 3000
    })
  } finally {
    savingMV.value = false
  }
}

// Load Mission and Vision
const loadMissionVision = () => {
  const mission = localStorage.getItem('caabmo_mission')
  const vision = localStorage.getItem('caabmo_vision')
  
  if (mission) missionVision.value.mission = mission
  if (vision) missionVision.value.vision = vision
}

// Open dialog for new section
const openNewDialog = () => {
  editingSection.value = null
  formData.value = {
    title: '',
    content: '',
    order: sections.value.length,
    is_active: true
  }
  selectedFile.value = null
  imagePreview.value = null
  dialogVisible.value = true
}

// Edit section
const editSection = (section) => {
  editingSection.value = section
  formData.value = {
    title: section.title,
    content: section.content,
    order: section.order,
    is_active: section.is_active
  }
  imagePreview.value = section.image_url ? `${API_URL}/${section.image_url}` : null
  selectedFile.value = null
  dialogVisible.value = true
}

// File selection
const onFileSelect = (event) => {
  selectedFile.value = event.files[0]
  // Create preview
  const reader = new FileReader()
  reader.onload = (e) => {
    imagePreview.value = e.target.result
  }
  reader.readAsDataURL(selectedFile.value)
}

// Save section
const saveSection = async () => {
  if (!formData.value.title || !formData.value.content) {
    toast.add({
      severity: 'warn',
      summary: 'Campos requeridos',
      detail: 'Por favor completa todos los campos obligatorios',
      life: 3000
    })
    return
  }

  saving.value = true
  try {
    let sectionId
    
    // Create or update section
    if (editingSection.value) {
      // Update existing section
      await axios.put(`${API_URL}/about/${editingSection.value.id}`, formData.value)
      sectionId = editingSection.value.id
      toast.add({
        severity: 'success',
        summary: 'Actualizado',
        detail: 'Sección actualizada exitosamente',
        life: 3000
      })
    } else {
      // Create new section
      const response = await axios.post(`${API_URL}/about/`, formData.value)
      sectionId = response.data.id
      toast.add({
        severity: 'success',
        summary: 'Creado',
        detail: 'Sección creada exitosamente',
        life: 3000
      })
    }

    // Upload image if selected
    if (selectedFile.value) {
      const formDataImage = new FormData()
      formDataImage.append('file', selectedFile.value)
      
      await axios.post(`${API_URL}/about/${sectionId}/upload-image`, formDataImage, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
    }

    // Reload sections
    await loadSections()
    dialogVisible.value = false
  } catch (error) {
    console.error('Error saving section:', error)
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'No se pudo guardar la sección',
      life: 3000
    })
  } finally {
    saving.value = false
  }
}

// Confirm delete
const confirmDelete = (section) => {
  sectionToDelete.value = section
  deleteDialogVisible.value = true
}

// Delete section
const deleteSection = async () => {
  deleting.value = true
  try {
    await axios.delete(`${API_URL}/about/${sectionToDelete.value.id}`)
    toast.add({
      severity: 'success',
      summary: 'Eliminado',
      detail: 'Sección eliminada exitosamente',
      life: 3000
    })
    await loadSections()
    deleteDialogVisible.value = false
  } catch (error) {
    console.error('Error deleting section:', error)
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'No se pudo eliminar la sección',
      life: 3000
    })
  } finally {
    deleting.value = false
  }
}

// Load user profile
const loadUserProfile = async () => {
  try {
    const user = JSON.parse(localStorage.getItem('user') || '{}')
    const userId = user.id
    
    if (userId) {
      const response = await axios.get(`${API_URL}/users/me/profile`, {
        params: { user_id: userId }
      })
      userProfile.value = response.data
      userName.value = response.data.full_name
      userRole.value = response.data.role === 'admin' ? 'Administrador' : 'Árbitro'
    }
  } catch (error) {
    console.error('Error loading user profile:', error)
  }
}

// Load data on mount
onMounted(() => {
  loadSections()
  loadUserProfile()
  loadMissionVision()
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
  cursor: pointer;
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
  transition: background-color 0.2s;
  overflow: hidden;
  cursor: pointer;
}

.user-avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 50%;
}

.user-avatar:hover {
  background: #374151;
}

.user-avatar i {
  font-size: 1.25rem;
}

.user-details {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.user-name {
  font-weight: 600;
  color: #1f2937;
}

.user-role {
  font-size: 0.875rem;
  color: #6b7280;
}

.user-menu-toggle {
  background: none;
  border: none;
  color: #6b7280;
  cursor: pointer;
  padding: 0.25rem;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: color 0.2s;
}

.user-menu-toggle:hover {
  color: #1f2937;
}

/* Main Content */
.dashboard-main {
  padding: 2rem;
  flex: 1;
}

/* Mission and Vision Section */
.mission-vision-section {
  background: white;
  border-radius: 0.5rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  padding: 2rem;
  margin-bottom: 2rem;
}

.section-subtitle {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1.5rem;
}

.mission-vision-container {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.save-mv-btn {
  align-self: flex-start;
  background: #ef4444;
  border: none;
  padding: 0.75rem 1.5rem;
  font-weight: 600;
}

.save-mv-btn:hover {
  background: #dc2626;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.page-title {
  font-size: 1.875rem;
  font-weight: 700;
  color: #1f2937;
}

.add-btn {
  background: #ef4444;
  border: none;
  padding: 0.75rem 1.5rem;
  font-weight: 600;
}

.add-btn:hover {
  background: #dc2626;
}

/* Data Table */
.data-table-container {
  background: white;
  border-radius: 0.5rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
}

.content-preview {
  max-width: 300px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.section-image-preview {
  width: 80px;
  height: 60px;
  object-fit: cover;
  border-radius: 0.25rem;
}

.no-image {
  color: #9ca3af;
  font-style: italic;
}

.action-buttons {
  display: flex;
  gap: 0.5rem;
}

/* Dialog */
.dialog-content {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  padding: 1rem 0;
}

.form-field {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.field-label {
  font-weight: 600;
  color: #374151;
  font-size: 0.875rem;
}

.image-preview {
  margin-top: 1rem;
  max-width: 100%;
  max-height: 200px;
  border-radius: 0.5rem;
  border: 2px solid #e5e7eb;
}

.checkbox-wrapper {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.checkbox-label {
  font-weight: 500;
  color: #374151;
  cursor: pointer;
}

/* Responsive */
@media (max-width: 768px) {
  .main-content {
    margin-left: 0;
    width: 100%;
  }
  
  .header-title {
    font-size: 1.25rem;
  }
  
  .dashboard-main {
    padding: 1rem;
  }
}
</style>
