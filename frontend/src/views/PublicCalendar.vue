<template>
  <div class="public-page">
    <PublicHeader />
    
    <main class="main-content">
      <div class="container">
        <h1 class="page-title">Calendario de Partidos</h1>
        
        <!-- Week Selector -->
        <div class="week-selector">
          <label class="selector-label">Seleccionar Semana:</label>
          <Dropdown 
            v-model="selectedWeek" 
            :options="weeks" 
            optionLabel="label"
            optionValue="value"
            placeholder="Seleccione una semana"
            class="week-dropdown"
          />
        </div>

        <!-- Loading State -->
        <div v-if="loading" class="loading-state">
          <i class="pi pi-spin pi-spinner" style="font-size: 2rem"></i>
          <p>Cargando calendario...</p>
        </div>

        <!-- Matches by Day -->
        <div v-else class="calendar-content">
          <!-- Viernes -->
          <div v-if="matchesByDay.Viernes.length > 0" class="day-section">
            <h2 class="day-title">Viernes</h2>
            <div class="matches-grid">
              <div 
                v-for="match in matchesByDay.Viernes" 
                :key="match.id"
                class="match-card"
              >
                <div class="match-header">
                  <h3 class="match-title">{{ match.game_title }}</h3>
                  <span v-if="match.shirt_color" class="shirt-badge">{{ match.shirt_color }}</span>
                </div>
                <div class="match-info">
                  <div class="info-row">
                    <i class="pi pi-clock"></i>
                    <span><strong>Entrada:</strong> {{ match.entry_time }}</span>
                  </div>
                  <div class="info-row">
                    <i class="pi pi-sign-out"></i>
                    <span><strong>Salida:</strong> {{ match.exit_time }}</span>
                  </div>
                  <div v-if="match.assigned_referees && match.assigned_referees.length > 0" class="referees-section">
                    <div class="referees-header">
                      <i class="pi pi-users"></i>
                      <strong>Árbitros Asignados:</strong>
                    </div>
                    <ul class="referees-list">
                      <li 
                        v-for="referee in match.assigned_referees" 
                        :key="referee.id"
                        class="referee-item"
                      >
                        <span class="referee-name">{{ referee.full_name }}</span>
                        <span 
                          :class="['referee-status', `status-${referee.status}`]"
                        >
                          {{ getStatusLabel(referee.status) }}
                        </span>
                      </li>
                    </ul>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Sábado -->
          <div v-if="matchesByDay.Sabado.length > 0" class="day-section">
            <h2 class="day-title">Sábado</h2>
            <div class="matches-grid">
              <div 
                v-for="match in matchesByDay.Sabado" 
                :key="match.id"
                class="match-card"
              >
                <div class="match-header">
                  <h3 class="match-title">{{ match.game_title }}</h3>
                  <span v-if="match.shirt_color" class="shirt-badge">{{ match.shirt_color }}</span>
                </div>
                <div class="match-info">
                  <div class="info-row">
                    <i class="pi pi-clock"></i>
                    <span><strong>Entrada:</strong> {{ match.entry_time }}</span>
                  </div>
                  <div class="info-row">
                    <i class="pi pi-sign-out"></i>
                    <span><strong>Salida:</strong> {{ match.exit_time }}</span>
                  </div>
                  <div v-if="match.assigned_referees && match.assigned_referees.length > 0" class="referees-section">
                    <div class="referees-header">
                      <i class="pi pi-users"></i>
                      <strong>Árbitros Asignados:</strong>
                    </div>
                    <ul class="referees-list">
                      <li 
                        v-for="referee in match.assigned_referees" 
                        :key="referee.id"
                        class="referee-item"
                      >
                        <span class="referee-name">{{ referee.full_name }}</span>
                        <span 
                          :class="['referee-status', `status-${referee.status}`]"
                        >
                          {{ getStatusLabel(referee.status) }}
                        </span>
                      </li>
                    </ul>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Domingo -->
          <div v-if="matchesByDay.Domingo.length > 0" class="day-section">
            <h2 class="day-title">Domingo</h2>
            <div class="matches-grid">
              <div 
                v-for="match in matchesByDay.Domingo" 
                :key="match.id"
                class="match-card"
              >
                <div class="match-header">
                  <h3 class="match-title">{{ match.game_title }}</h3>
                  <span v-if="match.shirt_color" class="shirt-badge">{{ match.shirt_color }}</span>
                </div>
                <div class="match-info">
                  <div class="info-row">
                    <i class="pi pi-clock"></i>
                    <span><strong>Entrada:</strong> {{ match.entry_time }}</span>
                  </div>
                  <div class="info-row">
                    <i class="pi pi-sign-out"></i>
                    <span><strong>Salida:</strong> {{ match.exit_time }}</span>
                  </div>
                  <div v-if="match.assigned_referees && match.assigned_referees.length > 0" class="referees-section">
                    <div class="referees-header">
                      <i class="pi pi-users"></i>
                      <strong>Árbitros Asignados:</strong>
                    </div>
                    <ul class="referees-list">
                      <li 
                        v-for="referee in match.assigned_referees" 
                        :key="referee.id"
                        class="referee-item"
                      >
                        <span class="referee-name">{{ referee.full_name }}</span>
                        <span 
                          :class="['referee-status', `status-${referee.status}`]"
                        >
                          {{ getStatusLabel(referee.status) }}
                        </span>
                      </li>
                    </ul>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Empty State -->
          <div v-if="!hasMatches" class="empty-state">
            <i class="pi pi-calendar" style="font-size: 4rem; color: #9ca3af;"></i>
            <p>No hay partidos programados para esta semana</p>
          </div>
        </div>
      </div>
    </main>

    <footer class="public-footer">
      <div class="container">
        <div class="footer-content">
          <img src="@/assets/Logo.png" alt="CAABMO Logo" class="footer-logo" />
          <p>&copy; 2025 CAABMO - Cuerpo de Árbitros y Anotadores de Baloncesto de Miahuatlán, Oaxaca</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, computed } from 'vue'
import PublicHeader from '@/components/PublicHeader.vue'
import Dropdown from 'primevue/dropdown'
import { matchesService, weeksService } from '@/services/api'

const selectedWeek = ref(null)
const weeks = ref([])
const loading = ref(false)
const matchesByDay = ref({
  Viernes: [],
  Sabado: [],
  Domingo: []
})

const hasMatches = computed(() => {
  return matchesByDay.value.Viernes.length > 0 ||
         matchesByDay.value.Sabado.length > 0 ||
         matchesByDay.value.Domingo.length > 0
})

const getStatusLabel = (status) => {
  const labels = {
    'pending': 'Pendiente',
    'confirmed': 'Confirmado',
    'rejected': 'Rechazado'
  }
  return labels[status] || status
}

const loadWeeks = async () => {
  try {
    const weeksData = await weeksService.getWeeks()
    weeks.value = weeksData.map(w => ({
      label: w.description,
      value: w.id
    }))
    
    // Seleccionar la semana actual por defecto
    const currentWeek = weeksData.find(w => w.is_current)
    if (currentWeek) {
      selectedWeek.value = currentWeek.id
    } else if (weeksData.length > 0) {
      selectedWeek.value = weeksData[0].id
    }
  } catch (error) {
    console.error('Error al cargar semanas:', error)
  }
}

const loadMatches = async () => {
  if (!selectedWeek.value) return
  
  loading.value = true
  try {
    const matches = await matchesService.getMatches(selectedWeek.value)
    
    // Agrupar por día
    matchesByDay.value = {
      Viernes: matches.filter(m => m.day === 'Viernes'),
      Sabado: matches.filter(m => m.day === 'Sabado' || m.day === 'Sábado'),
      Domingo: matches.filter(m => m.day === 'Domingo')
    }
  } catch (error) {
    console.error('Error al cargar partidos:', error)
  } finally {
    loading.value = false
  }
}

watch(selectedWeek, () => {
  loadMatches()
})

onMounted(async () => {
  await loadWeeks()
})
</script>

<style scoped>
.public-page {
  min-height: 100vh;
  background: #f9fafb;
  display: flex;
  flex-direction: column;
}

.main-content {
  flex: 1;
  padding: 3rem 2rem;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
}

.page-title {
  font-size: 2.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 2rem;
  text-align: center;
}

/* Week Selector */
.week-selector {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 3rem;
  justify-content: center;
}

.selector-label {
  font-weight: 600;
  color: #1f2937;
  font-size: 1rem;
}

.week-dropdown {
  min-width: 300px;
}

/* Loading State */
.loading-state {
  text-align: center;
  padding: 4rem 2rem;
  color: #6b7280;
}

.loading-state p {
  margin-top: 1rem;
  font-size: 1.125rem;
}

/* Calendar Content */
.calendar-content {
  display: flex;
  flex-direction: column;
  gap: 3rem;
}

.day-section {
  background: white;
  border-radius: 0.75rem;
  padding: 2rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.day-title {
  font-size: 1.75rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 1.5rem;
  padding-bottom: 0.75rem;
  border-bottom: 3px solid #ef4444;
}

.matches-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 1.5rem;
}

.match-card {
  background: #f9fafb;
  border: 1px solid #e5e7eb;
  border-radius: 0.5rem;
  padding: 1.5rem;
  transition: all 0.3s;
}

.match-card:hover {
  border-color: #ef4444;
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.2);
  transform: translateY(-2px);
}

.match-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
}

.match-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: #1f2937;
  margin: 0;
  flex: 1;
}

.shirt-badge {
  background: #ef4444;
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 0.25rem;
  font-size: 0.875rem;
  font-weight: 500;
}

.match-info {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.info-row {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #6b7280;
  font-size: 0.95rem;
}

.info-row i {
  color: #ef4444;
  font-size: 0.875rem;
}

.referees-section {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding-top: 0.75rem;
  margin-top: 0.75rem;
  border-top: 1px solid #e5e7eb;
}

.referees-header {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #1f2937;
  font-size: 0.95rem;
}

.referees-header i {
  color: #ef4444;
}

.referees-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.referee-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.5rem;
  background: white;
  border-radius: 0.375rem;
  border: 1px solid #e5e7eb;
}

.referee-name {
  color: #1f2937;
  font-weight: 500;
  font-size: 0.875rem;
}

.referee-status {
  padding: 0.25rem 0.5rem;
  border-radius: 0.25rem;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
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

/* Empty State */
.empty-state {
  text-align: center;
  padding: 4rem 2rem;
  color: #6b7280;
}

.empty-state p {
  margin-top: 1rem;
  font-size: 1.25rem;
}

/* Footer */
.public-footer {
  background: #1f2937;
  color: white;
  padding: 2rem;
  text-align: center;
  margin-top: auto;
}

.footer-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
}

.footer-logo {
  width: 50px;
  height: 50px;
  object-fit: cover;
  opacity: 0.9;
  border-radius: 50%;
}

.public-footer p {
  margin: 0;
  opacity: 0.9;
}

@media (max-width: 768px) {
  .page-title {
    font-size: 2rem;
  }
  
  .week-selector {
    flex-direction: column;
    align-items: stretch;
  }
  
  .week-dropdown {
    width: 100%;
  }
  
  .matches-grid {
    grid-template-columns: 1fr;
  }
}
</style>
