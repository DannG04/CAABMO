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
          <h1 class="header-title">INICIO</h1>
          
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

      <!-- Dashboard Content -->
      <main class="dashboard-main">
        <!-- Welcome Message -->
        <h2 class="welcome-message">
          Bienvenido de nuevo, {{ userName }}
        </h2>

        <div class="cards-grid">
          <!-- Próximos Partidos Asignados Card -->
          <div class="card-wrapper matches-card">
            <Card class="custom-card">
              <template #title>
                <div class="card-title">
                  Próximos Partidos Asignados
                </div>
              </template>
              <template #content>
                <div v-if="upcomingMatches.length > 0" class="matches-list">
                  <div 
                    v-for="match in upcomingMatches" 
                    :key="match.id"
                    class="match-item"
                  >
                    <div class="match-header">
                      <h3 class="match-title">{{ match.title }}</h3>
                      <span class="match-time">{{ match.time }}</span>
                    </div>
                    
                    <!-- Badge de estado -->
                    <div v-if="match.status" class="match-status">
                      <span 
                        :class="{
                          'status-pending': match.status === 'pending',
                          'status-confirmed': match.status === 'confirmed',
                          'status-rejected': match.status === 'rejected'
                        }"
                        class="status-badge"
                      >
                        <i 
                          :class="{
                            'pi pi-clock': match.status === 'pending',
                            'pi pi-check': match.status === 'confirmed',
                            'pi pi-times': match.status === 'rejected'
                          }"
                        ></i>
                        {{ 
                          match.status === 'pending' ? 'Pendiente' : 
                          match.status === 'confirmed' ? 'Confirmado' : 
                          'Rechazado' 
                        }}
                      </span>
                    </div>
                    
                    <div class="match-actions">
                      <Button 
                        v-if="match.status === 'pending'"
                        label="Confirmar" 
                        size="small" 
                        icon="pi pi-check"
                        class="bg-green-600 hover:bg-green-700 border-green-600"
                        @click="confirmMatch(match)"
                      />
                      <Button 
                        v-if="match.status === 'pending'"
                        label="Rechazar" 
                        size="small"
                        icon="pi pi-times" 
                        severity="danger"
                        @click="rejectMatch(match)"
                      />
                      <Button 
                        label="Ver detalles" 
                        size="small" 
                        outlined
                        @click="viewMatchDetails(match)"
                      />
                    </div>
                  </div>
                </div>
                <div v-else class="no-matches">
                  No hay partidos asignados próximamente
                </div>
              </template>
            </Card>
          </div>

          <!-- Acceso Rápido Card -->
          <div class="card-wrapper">
            <Card class="custom-card">
              <template #title>
                <div class="card-title">
                  Acceso Rápido
                </div>
              </template>
              <template #content>
                <div class="quick-access-buttons">
                  <Button 
                    label="Agregar Usuarios" 
                    icon="pi pi-user-plus" 
                    class="quick-access-btn"
                    @click="navigateTo('/usuarios')"
                  />
                  <Button 
                    label="Modificar Reglamentos" 
                    icon="pi pi-file-edit" 
                    class="quick-access-btn"
                    @click="navigateTo('/reglamento')"
                  />
                </div>
              </template>
            </Card>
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
import Card from 'primevue/card'
import Button from 'primevue/button'
import Menu from 'primevue/menu'
import { matchesService } from '@/services/api'
import { useToast } from 'primevue/usetoast'
import axios from 'axios'

const router = useRouter()
const toast = useToast()

// User data
const userName = ref('Alejandro Jarillo')
const userRole = ref('Administrador')
const userId = ref(null)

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

// Upcoming matches
const upcomingMatches = ref([])
const loading = ref(false)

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

const viewMatchDetails = (match) => {
  console.log('Ver detalles del partido:', match)
  // Navigate to match details or show dialog
}

const navigateTo = (path) => {
  router.push(path)
}

const loadUserMatches = async () => {
  if (!userId.value) return
  
  loading.value = true
  try {
    const matches = await matchesService.getRefereeMatches(userId.value)
    
    // Obtener estado de confirmación para cada partido
    const token = localStorage.getItem('token')
    const matchesWithStatus = await Promise.all(
      matches.slice(0, 5).map(async (match) => {
        try {
          const response = await axios.get(`http://localhost:8000/matches/${match.id}`, {
            headers: { Authorization: `Bearer ${token}` }
          })
          
          // Buscar el estado de este árbitro
          const refereeAssignment = response.data.assigned_referees.find(
            ref => ref.id === userId.value
          )
          
          return {
            id: match.id,
            title: match.game_title,
            time: `${match.day} - ${match.entry_time}`,
            status: refereeAssignment?.status || 'pending'
          }
        } catch (error) {
          return {
            id: match.id,
            title: match.game_title,
            time: `${match.day} - ${match.entry_time}`,
            status: 'pending'
          }
        }
      })
    )
    
    upcomingMatches.value = matchesWithStatus
  } catch (error) {
    console.error('Error al cargar partidos:', error)
  } finally {
    loading.value = false
  }
}

const confirmMatch = async (match) => {
  try {
    const token = localStorage.getItem('token')
    await axios.put(
      `http://localhost:8000/matches/${match.id}/confirm?user_id=${userId.value}`,
      {},
      { headers: { Authorization: `Bearer ${token}` } }
    )
    
    toast.add({
      severity: 'success',
      summary: 'Confirmado',
      detail: 'Has confirmado tu asistencia al partido',
      life: 3000
    })
    
    await loadUserMatches()
  } catch (error) {
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'No se pudo confirmar la asistencia',
      life: 3000
    })
  }
}

const rejectMatch = async (match) => {
  try {
    const token = localStorage.getItem('token')
    await axios.put(
      `http://localhost:8000/matches/${match.id}/reject?user_id=${userId.value}`,
      {},
      { headers: { Authorization: `Bearer ${token}` } }
    )
    
    toast.add({
      severity: 'warn',
      summary: 'Rechazado',
      detail: 'Has rechazado la asignación del partido',
      life: 3000
    })
    
    await loadUserMatches()
  } catch (error) {
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'No se pudo rechazar la asignación',
      life: 3000
    })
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
  if (user.id) {
    userId.value = user.id
    await loadUserMatches()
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

.welcome-message {
  font-size: 1.875rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 2rem;
}

.cards-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.5rem;
}

@media (max-width: 1024px) {
  .cards-grid {
    grid-template-columns: 1fr;
  }
  
  .main-content {
    margin-left: 0;
  }
}

/* Card Styles */
.card-wrapper {
  height: 100%;
}

.matches-card :deep(.p-card) {
  border: 3px solid #8b5cf6;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.custom-card :deep(.p-card) {
  height: 100%;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.card-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
}

/* Matches List Styles */
.matches-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.match-item {
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  padding: 1rem;
}

.match-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 0.75rem;
}

.match-title {
  font-size: 1rem;
  font-weight: 500;
  color: #1f2937;
  margin: 0;
}

.match-time {
  font-size: 0.875rem;
  color: #6b7280;
  white-space: nowrap;
}

.match-status {
  margin-bottom: 0.75rem;
}

.status-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.375rem 0.75rem;
  border-radius: 0.375rem;
  font-size: 0.875rem;
  font-weight: 500;
}

.status-pending {
  background: #fef3c7;
  color: #92400e;
}

.status-confirmed {
  background: #d1fae5;
  color: #065f46;
}

.status-rejected {
  background: #fee2e2;
  color: #991b1b;
}

.match-actions {
  display: flex;
  justify-content: flex-end;
  gap: 0.5rem;
}

.no-matches {
  text-align: center;
  color: #6b7280;
  padding: 1rem 0;
}

/* Quick Access Buttons */
.quick-access-buttons {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.quick-access-btn {
  width: 100%;
  background: #4b5563;
  border-color: #4b5563;
  color: white;
  padding: 0.75rem 1rem;
  font-weight: 500;
  transition: all 0.2s;
}

.quick-access-btn:hover {
  background: #374151;
  border-color: #374151;
}

.quick-access-btn :deep(.p-button-icon) {
  font-size: 1.125rem;
}
</style>
