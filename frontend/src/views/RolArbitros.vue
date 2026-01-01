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
          <h1 class="header-title">Rol de Árbitros</h1>
          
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
        <h2 class="page-title">Gestionar Rol de Árbitros</h2>

        <!-- Week Selector -->
        <div class="week-selector">
          <label class="selector-label">Seleccionar Semana:</label>
          <Dropdown 
            v-model="selectedWeek" 
            :options="weeks" 
            optionLabel="label"
            optionValue="value"
            placeholder="Semana del 29 de Sep al 05 de Oct"
            class="week-dropdown"
          />
          <span v-if="isWeekEnded" class="week-status-badge ended">
            <i class="pi pi-check-circle"></i>
            Semana Finalizada
          </span>
          <span v-else-if="selectedWeek" class="week-status-badge active">
            <i class="pi pi-clock"></i>
            Semana Activa
          </span>
        </div>

        <!-- Viernes Section -->
        <div class="day-section">
          <h3 class="day-title">Registrar Partidos del Viernes</h3>
          
          <div 
            v-for="(partido, index) in partidos.viernes" 
            :key="`viernes-${index}`"
            class="partido-form"
          >
            <div class="form-grid">
              <div class="form-field">
                <label class="field-label">Partido</label>
                <InputText 
                  v-model="partido.nombre"
                  placeholder="Ej: Final Juvenil"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Árbitro(s)</label>
                <MultiSelect 
                  v-model="partido.arbitros"
                  :options="arbitros"
                  optionLabel="label"
                  optionValue="value"
                  placeholder="Seleccione árbitro(s)"
                  class="w-full"
                  display="chip"
                />
                <!-- Mostrar estado de confirmación -->
                <div v-if="partido.assignedReferees && partido.assignedReferees.length > 0" class="referee-status-list">
                  <div 
                    v-for="referee in partido.assignedReferees" 
                    :key="referee.id"
                    class="referee-status-item"
                  >
                    <span class="referee-name">{{ referee.full_name }}</span>
                    <span 
                      :class="{
                        'status-pending': referee.status === 'pending',
                        'status-confirmed': referee.status === 'confirmed',
                        'status-rejected': referee.status === 'rejected'
                      }"
                      class="referee-status-badge"
                    >
                      <i 
                        :class="{
                          'pi pi-clock': referee.status === 'pending',
                          'pi pi-check': referee.status === 'confirmed',
                          'pi pi-times': referee.status === 'rejected'
                        }"
                      ></i>
                      {{ 
                        referee.status === 'pending' ? 'Pendiente' : 
                        referee.status === 'confirmed' ? 'Confirmado' : 
                        'Rechazado' 
                      }}
                    </span>
                  </div>
                </div>
              </div>

              <div class="form-field">
                <label class="field-label">Entrada</label>
                <Calendar
                  v-model="partido.entrada"
                  timeOnly
                  hourFormat="12"
                  placeholder="06:00 PM"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Salida</label>
                <Calendar
                  v-model="partido.salida"
                  timeOnly
                  hourFormat="12"
                  placeholder="08:00 PM"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Playera</label>
                <InputText 
                  v-model="partido.playera"
                  placeholder="Ej: Gris"
                  class="w-full"
                />
              </div>
            </div>
          </div>

          <Button 
            label="Añadir Otro Partido al Viernes" 
            icon="pi pi-plus"
            class="btn-add-partido"
            @click="addPartido('viernes')"
          />
        </div>

        <!-- Sábado Section -->
        <div class="day-section">
          <h3 class="day-title">Registrar Partidos del Sábado</h3>
          
          <div 
            v-for="(partido, index) in partidos.sabado" 
            :key="`sabado-${index}`"
            class="partido-form"
          >
            <div class="form-grid">
              <div class="form-field">
                <label class="field-label">Partido</label>
                <InputText 
                  v-model="partido.nombre"
                  placeholder="Ej: Final Juvenil"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Árbitro(s)</label>
                <MultiSelect 
                  v-model="partido.arbitros"
                  :options="arbitros"
                  optionLabel="label"
                  optionValue="value"
                  placeholder="Seleccione árbitro(s)"
                  class="w-full"
                  display="chip"
                />
                <!-- Mostrar estado de confirmación -->
                <div v-if="partido.assignedReferees && partido.assignedReferees.length > 0" class="referee-status-list">
                  <div 
                    v-for="referee in partido.assignedReferees" 
                    :key="referee.id"
                    class="referee-status-item"
                  >
                    <span class="referee-name">{{ referee.full_name }}</span>
                    <span 
                      :class="{
                        'status-pending': referee.status === 'pending',
                        'status-confirmed': referee.status === 'confirmed',
                        'status-rejected': referee.status === 'rejected'
                      }"
                      class="referee-status-badge"
                    >
                      <i 
                        :class="{
                          'pi pi-clock': referee.status === 'pending',
                          'pi pi-check': referee.status === 'confirmed',
                          'pi pi-times': referee.status === 'rejected'
                        }"
                      ></i>
                      {{ 
                        referee.status === 'pending' ? 'Pendiente' : 
                        referee.status === 'confirmed' ? 'Confirmado' : 
                        'Rechazado' 
                      }}
                    </span>
                  </div>
                </div>
              </div>

              <div class="form-field">
                <label class="field-label">Entrada</label>
                <Calendar
                  v-model="partido.entrada"
                  timeOnly
                  hourFormat="12"
                  placeholder="06:00 PM"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Salida</label>
                <Calendar
                  v-model="partido.salida"
                  timeOnly
                  hourFormat="12"
                  placeholder="08:00 PM"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Playera</label>
                <InputText 
                  v-model="partido.playera"
                  placeholder="Ej: Gris"
                  class="w-full"
                />
              </div>
            </div>
          </div>

          <Button 
            label="Añadir Otro Partido al Sábado" 
            icon="pi pi-plus"
            class="btn-add-partido"
            @click="addPartido('sabado')"
          />
        </div>

        <!-- Domingo Section -->
        <div class="day-section">
          <h3 class="day-title">Registrar Partidos del Domingo</h3>
          
          <div 
            v-for="(partido, index) in partidos.domingo" 
            :key="`domingo-${index}`"
            class="partido-form"
          >
            <div class="form-grid">
              <div class="form-field">
                <label class="field-label">Partido</label>
                <InputText 
                  v-model="partido.nombre"
                  placeholder="Ej: Final Juvenil"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Árbitro(s)</label>
                <MultiSelect 
                  v-model="partido.arbitros"
                  :options="arbitros"
                  optionLabel="label"
                  optionValue="value"
                  placeholder="Seleccione árbitro(s)"
                  class="w-full"
                  display="chip"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Entrada</label>
                <Calendar
                  v-model="partido.entrada"
                  timeOnly
                  hourFormat="12"
                  placeholder="06:00 PM"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Salida</label>
                <Calendar
                  v-model="partido.salida"
                  timeOnly
                  hourFormat="12"
                  placeholder="08:00 PM"
                  class="w-full"
                />
              </div>

              <div class="form-field">
                <label class="field-label">Playera</label>
                <InputText 
                  v-model="partido.playera"
                  placeholder="Ej: Gris"
                  class="w-full"
                />
              </div>
            </div>
          </div>

          <Button 
            label="Añadir Otro Partido al Domingo" 
            icon="pi pi-plus"
            class="btn-add-partido"
            @click="addPartido('domingo')"
          />
        </div>

        <!-- Save Button -->
        <Button 
          label="Guardar Rol de la Semana" 
          class="btn-save"
          @click="saveRol"
        />
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import Sidebar from '@/components/Sidebar.vue'
import Menu from 'primevue/menu'
import InputText from 'primevue/inputtext'
import Button from 'primevue/button'
import Dropdown from 'primevue/dropdown'
import Calendar from 'primevue/calendar'
import MultiSelect from 'primevue/multiselect'
import { weeksService, matchesService, usersService } from '@/services/api'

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

// Week selector
const selectedWeek = ref(null)
const weeks = ref([])
const loading = ref(false)
const isWeekEnded = ref(false)

// Árbitros disponibles
const arbitros = ref([])

// Partidos data
const partidos = ref({
  viernes: [
    {
      nombre: '',
      arbitros: [],
      entrada: null,
      salida: null,
      playera: ''
    }
  ],
  sabado: [
    {
      nombre: '',
      arbitros: [],
      entrada: null,
      salida: null,
      playera: ''
    }
  ],
  domingo: [
    {
      nombre: '',
      arbitros: [],
      entrada: null,
      salida: null,
      playera: ''
    }
  ]
})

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

const loadWeeks = async () => {
  try {
    const weeksData = await weeksService.getWeeks()
    weeks.value = weeksData.map(w => ({
      label: w.description,
      value: w.id,
      endDate: w.end_date // Asumiendo que el backend devuelve esto
    }))
    
    // Seleccionar la semana actual por defecto
    const currentWeek = weeksData.find(w => w.is_current)
    if (currentWeek) {
      selectedWeek.value = currentWeek.id
      checkIfWeekEnded()
    }
  } catch (error) {
    console.error('Error al cargar semanas:', error)
    alert('Error al cargar semanas')
  }
}

const checkIfWeekEnded = () => {
  const selectedWeekData = weeks.value.find(w => w.value === selectedWeek.value)
  if (selectedWeekData) {
    // Extraer la fecha final de la descripción de la semana
    // Formato esperado: "Semana del 29 de Sep al 05 de Oct"
    const description = selectedWeekData.label
    const match = description.match(/al (\d{1,2}) de (\w+)/)
    
    if (match) {
      const day = parseInt(match[1])
      const monthName = match[2]
      const months = {
        'Ene': 0, 'Feb': 1, 'Mar': 2, 'Abr': 3, 'May': 4, 'Jun': 5,
        'Jul': 6, 'Ago': 7, 'Sep': 8, 'Oct': 9, 'Nov': 10, 'Dic': 11
      }
      
      const currentYear = new Date().getFullYear()
      const endDate = new Date(currentYear, months[monthName], day, 23, 59, 59)
      const today = new Date()
      
      isWeekEnded.value = today > endDate
    }
  }
}

const loadArbitros = async () => {
  try {
    const users = await usersService.getUsersByRole('arbitro')
    arbitros.value = users.map(u => ({
      label: u.full_name,
      value: u.id
    }))
  } catch (error) {
    console.error('Error al cargar árbitros:', error)
    alert('Error al cargar árbitros')
  }
}

const loadMatchesForWeek = async () => {
  if (!selectedWeek.value) return
  
  loading.value = true
  try {
    const matches = await matchesService.getMatches(selectedWeek.value)
    
    // Resetear partidos
    partidos.value = {
      viernes: [],
      sabado: [],
      domingo: []
    }
    
    // Agrupar por día
    matches.forEach(match => {
      const dia = match.day.toLowerCase()
      if (partidos.value[dia]) {
        const entrada = match.entry_time ? new Date(`1970-01-01T${match.entry_time}`) : null
        const salida = match.exit_time ? new Date(`1970-01-01T${match.exit_time}`) : null
        
        partidos.value[dia].push({
          id: match.id,
          nombre: match.game_title,
          arbitros: match.assigned_referees?.map(r => r.id) || [],
          assignedReferees: match.assigned_referees || [],
          entrada: entrada,
          salida: salida,
          playera: match.shirt_color || ''
        })
      }
    })
    
    // Agregar un partido vacío por día si no hay ninguno
    if (partidos.value.viernes.length === 0) {
      partidos.value.viernes.push(createEmptyPartido())
    }
    if (partidos.value.sabado.length === 0) {
      partidos.value.sabado.push(createEmptyPartido())
    }
    if (partidos.value.domingo.length === 0) {
      partidos.value.domingo.push(createEmptyPartido())
    }
  } catch (error) {
    console.error('Error al cargar partidos:', error)
  } finally {
    loading.value = false
  }
}

const createEmptyPartido = () => ({
  nombre: '',
  arbitros: [],
  entrada: null,
  salida: null,
  playera: ''
})

const addPartido = (dia) => {
  partidos.value[dia].push(createEmptyPartido())
}

const formatTime = (date) => {
  if (!date) return null
  const hours = String(date.getHours()).padStart(2, '0')
  const minutes = String(date.getMinutes()).padStart(2, '0')
  return `${hours}:${minutes}:00`
}

const saveRol = async () => {
  if (!selectedWeek.value) {
    alert('Seleccione una semana')
    return
  }
  
  loading.value = true
  try {
    // Guardar partidos de cada día
    for (const [dia, partidosList] of Object.entries(partidos.value)) {
      const dayName = dia.charAt(0).toUpperCase() + dia.slice(1)
      
      for (const partido of partidosList) {
        if (!partido.nombre) continue
        
        const matchData = {
          week_id: selectedWeek.value,
          day: dayName,
          game_title: partido.nombre,
          entry_time: formatTime(partido.entrada),
          exit_time: formatTime(partido.salida),
          shirt_color: partido.playera,
          referee_ids: partido.arbitros
        }
        
        if (partido.id) {
          // Actualizar
          await matchesService.updateMatch(partido.id, matchData)
        } else {
          // Crear nuevo
          await matchesService.createMatch(matchData)
        }
      }
    }
    
    alert('Rol guardado exitosamente')
    await loadMatchesForWeek()
  } catch (error) {
    console.error('Error al guardar rol:', error)
    alert(error.response?.data?.detail || 'Error al guardar rol')
  } finally {
    loading.value = false
  }
}

// Watch para cargar partidos cuando cambia la semana
watch(selectedWeek, () => {
  loadMatchesForWeek()
  checkIfWeekEnded()
})

// Load user data from localStorage
onMounted(async () => {
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  if (user.name) {
    userName.value = user.name
  }
  if (user.role) {
    userRole.value = user.role === 'admin' ? 'Administrador' : 'Árbitro'
  }
  
  await loadWeeks()
  await loadArbitros()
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

/* Week Selector */
.week-selector {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 2rem;
}

.selector-label {
  font-size: 1rem;
  font-weight: 600;
  color: #1f2937;
}

.week-dropdown {
  min-width: 300px;
}

.week-dropdown :deep(.p-dropdown) {
  border: 1px solid #d1d5db;
  border-radius: 0.375rem;
}

.week-status-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  border-radius: 0.375rem;
  font-size: 0.875rem;
  font-weight: 600;
  margin-left: 1rem;
}

.week-status-badge i {
  font-size: 1rem;
}

.week-status-badge.active {
  background: #dbeafe;
  color: #1e40af;
}

.week-status-badge.ended {
  background: #d1fae5;
  color: #065f46;
}

/* Day Section */
.day-section {
  margin-bottom: 2.5rem;
  padding: 1.5rem;
  background: #f9fafb;
  border-radius: 0.5rem;
}

.day-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 1.5rem;
}

/* Partido Form */
.partido-form {
  margin-bottom: 1.5rem;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 1rem;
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
.form-field :deep(.p-calendar),
.form-field :deep(.p-calendar input) {
  width: 100%;
  border: 1px solid #d1d5db;
  border-radius: 0.375rem;
  padding: 0.625rem;
  font-size: 0.875rem;
  transition: all 0.2s;
}

.form-field :deep(.p-inputtext:focus),
.form-field :deep(.p-calendar input:focus) {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
  outline: none;
}

/* Buttons */
.btn-add-partido {
  background: #3b82f6;
  border-color: #3b82f6;
  color: white;
  padding: 0.625rem 1.25rem;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: 0.375rem;
  transition: all 0.2s;
}

.btn-add-partido:hover {
  background: #2563eb;
  border-color: #2563eb;
}

.btn-save {
  width: 100%;
  background: #3b82f6;
  border-color: #3b82f6;
  color: white;
  padding: 0.875rem;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 0.375rem;
  transition: all 0.2s;
  margin-top: 2rem;
}

.btn-save:hover {
  background: #2563eb;
  border-color: #2563eb;
}

/* Referee Status */
.referee-status-list {
  margin-top: 0.75rem;
  padding: 0.75rem;
  background: #f9fafb;
  border-radius: 0.375rem;
  border: 1px solid #e5e7eb;
}

.referee-status-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.5rem;
  margin-bottom: 0.5rem;
  background: white;
  border-radius: 0.25rem;
}

.referee-status-item:last-child {
  margin-bottom: 0;
}

.referee-name {
  font-size: 0.875rem;
  font-weight: 500;
  color: #374151;
}

.referee-status-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.375rem;
  padding: 0.25rem 0.625rem;
  border-radius: 0.25rem;
  font-size: 0.75rem;
  font-weight: 600;
}

@media (max-width: 1024px) {
  .main-content {
    margin-left: 0;
  }
  
  .form-grid {
    grid-template-columns: 1fr;
  }
  
  .week-selector {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .week-dropdown {
    width: 100%;
  }
}
</style>
