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
          <h1 class="header-title">Gestionar Usuarios</h1>
          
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
        <h2 class="page-title">Gestionar Usuarios</h2>

        <!-- Add User Button -->
        <div class="actions-bar">
          <Button 
            label="Agregar Nuevo Usuario" 
            icon="pi pi-user-plus"
            class="btn-add-user"
            @click="showAddUserDialog"
          />
        </div>

        <!-- Users Table -->
        <div class="users-section">
          <h3 class="section-title">Usuarios</h3>
          
          <DataTable 
            :value="usuarios" 
            class="custom-table"
            stripedRows
          >
            <Column field="nombre" header="Nombre" style="min-width: 250px"></Column>
            <Column field="rol" header="Rol" style="min-width: 150px"></Column>
            <Column field="estado" header="Estado" style="min-width: 120px">
              <template #body="slotProps">
                <span :class="['status-badge', slotProps.data.estado.toLowerCase()]">
                  {{ slotProps.data.estado }}
                </span>
              </template>
            </Column>
            <Column header="Acciones" style="min-width: 200px">
              <template #body="slotProps">
                <div class="action-buttons">
                  <Button 
                    label="Editar" 
                    icon="pi pi-pencil"
                    class="btn-edit"
                    @click="editUser(slotProps.data)"
                  />
                  <Button 
                    label="Eliminar" 
                    icon="pi pi-trash"
                    class="btn-delete"
                    @click="deleteUser(slotProps.data)"
                  />
                </div>
              </template>
            </Column>
          </DataTable>
        </div>
      </main>
    </div>

    <!-- Add/Edit User Dialog -->
    <Dialog 
      v-model:visible="userDialogVisible" 
      :header="isEditMode ? 'Editar Usuario' : 'Agregar Nuevo Usuario'"
      :modal="true"
      :style="{ width: '500px' }"
      class="user-dialog"
    >
      <div class="dialog-form">
        <div class="form-field">
          <label class="field-label">Nombre Completo</label>
          <InputText 
            v-model="currentUser.nombre"
            placeholder="Ej: Juan López Ruiz"
            class="w-full"
          />
        </div>

        <div class="form-field">
          <label class="field-label">Correo Electrónico</label>
          <InputText 
            v-model="currentUser.email"
            type="email"
            placeholder="Ej: juan.lopez@ejemplo.com"
            class="w-full"
          />
        </div>

        <div class="form-field">
          <label class="field-label">Contraseña</label>
          <Password 
            v-model="currentUser.password"
            :placeholder="isEditMode ? 'Dejar vacío para mantener actual' : 'Ingrese contraseña'"
            class="w-full"
            toggleMask
            :feedback="false"
          />
        </div>

        <div class="form-field">
          <label class="field-label">Rol</label>
          <Dropdown 
            v-model="currentUser.rol"
            :options="rolesOptions"
            optionLabel="label"
            optionValue="value"
            placeholder="Seleccione un rol"
            class="w-full"
          />
        </div>

        <div class="form-field">
          <label class="field-label">Estado</label>
          <Dropdown 
            v-model="currentUser.estado"
            :options="estadosOptions"
            optionLabel="label"
            optionValue="value"
            placeholder="Seleccione un estado"
            class="w-full"
          />
        </div>
      </div>

      <template #footer>
        <Button 
          label="Cancelar" 
          icon="pi pi-times" 
          class="btn-cancel"
          @click="userDialogVisible = false" 
        />
        <Button 
          :label="isEditMode ? 'Guardar Cambios' : 'Agregar Usuario'" 
          icon="pi pi-check" 
          class="btn-save-user"
          @click="saveUser" 
        />
      </template>
    </Dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import Sidebar from '@/components/Sidebar.vue'
import Menu from 'primevue/menu'
import Button from 'primevue/button'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Dialog from 'primevue/dialog'
import InputText from 'primevue/inputtext'
import Password from 'primevue/password'
import Dropdown from 'primevue/dropdown'
import { usersService } from '@/services/api'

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

// Usuarios data
const usuarios = ref([])
const loading = ref(false)

// Dialog
const userDialogVisible = ref(false)
const isEditMode = ref(false)
const currentUser = ref({
  nombre: '',
  email: '',
  password: '',
  rol: null,
  estado: null
})

// Options
const roles = ref(['admin', 'arbitro'])
const estados = ref([true, false])

const rolesOptions = ref([
  { label: 'Administrador', value: 'admin' },
  { label: 'Árbitro', value: 'arbitro' }
])

const estadosOptions = ref([
  { label: 'Activo', value: true },
  { label: 'Inactivo', value: false }
])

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

const loadUsers = async () => {
  loading.value = true
  try {
    const users = await usersService.getUsers()
    usuarios.value = users.map(u => ({
      id: u.id,
      nombre: u.full_name,
      email: u.username,
      rol: u.role === 'admin' ? 'Administrador' : 'Árbitro',
      roleValue: u.role,
      estado: u.is_active ? 'Activo' : 'Inactivo',
      estadoValue: u.is_active
    }))
  } catch (error) {
    console.error('Error al cargar usuarios:', error)
    alert('Error al cargar usuarios')
  } finally {
    loading.value = false
  }
}

const showAddUserDialog = () => {
  isEditMode.value = false
  currentUser.value = {
    nombre: '',
    email: '',
    password: '',
    rol: null,
    estado: true
  }
  userDialogVisible.value = true
}

const editUser = (user) => {
  isEditMode.value = true
  currentUser.value = { 
    id: user.id,
    nombre: user.nombre,
    email: user.email,
    password: '',
    rol: user.roleValue,
    estado: user.estadoValue
  }
  userDialogVisible.value = true
}

const deleteUser = async (user) => {
  if (confirm(`¿Está seguro que desea eliminar a ${user.nombre}?`)) {
    try {
      await usersService.deleteUser(user.id)
      await loadUsers()
      alert('Usuario eliminado exitosamente')
    } catch (error) {
      console.error('Error al eliminar usuario:', error)
      alert('Error al eliminar usuario')
    }
  }
}

const saveUser = async () => {
  if (!currentUser.value.nombre || !currentUser.value.email || !currentUser.value.rol) {
    alert('Por favor complete todos los campos requeridos')
    return
  }

  try {
    const userData = {
      full_name: currentUser.value.nombre,
      username: currentUser.value.email,
      role: currentUser.value.rol,
      is_active: currentUser.value.estado
    }

    if (isEditMode.value) {
      if (currentUser.value.password) {
        userData.password = currentUser.value.password
      }
      await usersService.updateUser(currentUser.value.id, userData)
      alert('Usuario actualizado exitosamente')
    } else {
      if (!currentUser.value.password) {
        alert('La contraseña es requerida para nuevos usuarios')
        return
      }
      userData.password = currentUser.value.password
      await usersService.createUser(userData)
      alert('Usuario creado exitosamente')
    }

    userDialogVisible.value = false
    await loadUsers()
  } catch (error) {
    console.error('Error al guardar usuario:', error)
    alert(error.response?.data?.detail || 'Error al guardar usuario')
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
  await loadUsers()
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

/* Actions Bar */
.actions-bar {
  margin-bottom: 2rem;
}

.btn-add-user {
  background: #10b981;
  border-color: #10b981;
  color: white;
  padding: 0.625rem 1.25rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.btn-add-user:hover {
  background: #059669;
  border-color: #059669;
}

/* Users Section */
.users-section {
  margin-bottom: 2rem;
}

.section-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 1.5rem;
}

/* Table Styles */
.custom-table {
  border: 1px solid #e5e7eb;
  border-radius: 0.5rem;
  overflow: hidden;
}

.custom-table :deep(.p-datatable-header) {
  background: #f9fafb;
  border-bottom: 1px solid #e5e7eb;
}

.custom-table :deep(.p-datatable-thead > tr > th) {
  background: #f9fafb;
  color: #1f2937;
  font-weight: 600;
  padding: 1rem;
  border-bottom: 2px solid #e5e7eb;
}

.custom-table :deep(.p-datatable-tbody > tr > td) {
  padding: 1rem;
  border-bottom: 1px solid #e5e7eb;
}

.custom-table :deep(.p-datatable-tbody > tr:hover) {
  background: #f9fafb;
}

/* Status Badge */
.status-badge {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  font-weight: 500;
}

.status-badge.activo {
  background: #d1fae5;
  color: #065f46;
}

.status-badge.inactivo {
  background: #fee2e2;
  color: #991b1b;
}

/* Action Buttons in Table */
.action-buttons {
  display: flex;
  gap: 0.5rem;
}

.btn-edit {
  background: #3b82f6;
  border-color: #3b82f6;
  color: white;
  padding: 0.375rem 0.75rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.btn-edit:hover {
  background: #2563eb;
  border-color: #2563eb;
}

.btn-delete {
  background: #ef4444;
  border-color: #ef4444;
  color: white;
  padding: 0.375rem 0.75rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.btn-delete:hover {
  background: #dc2626;
  border-color: #dc2626;
}

/* Dialog Styles */
.dialog-form {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
  padding: 1rem 0;
}

.form-field {
  display: flex;
  flex-direction: column;
}

.field-label {
  font-size: 0.875rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.form-field :deep(.p-inputtext),
.form-field :deep(.p-password input),
.form-field :deep(.p-dropdown) {
  width: 100%;
  border: 1px solid #d1d5db;
  border-radius: 0.375rem;
  padding: 0.625rem;
  font-size: 0.875rem;
  transition: all 0.2s;
}

.form-field :deep(.p-inputtext:focus),
.form-field :deep(.p-password input:focus) {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
  outline: none;
}

.btn-cancel {
  background: #6b7280;
  border-color: #6b7280;
  color: white;
  padding: 0.625rem 1.25rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
}

.btn-cancel:hover {
  background: #4b5563;
  border-color: #4b5563;
}

.btn-save-user {
  background: #3b82f6;
  border-color: #3b82f6;
  color: white;
  padding: 0.625rem 1.25rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
}

.btn-save-user:hover {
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
