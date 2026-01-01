<template>
  <div class="public-page">
    <PublicHeader />
    
    <main class="main-content">
      <section class="hero-section">
        <div class="hero-content">
          <img src="@/assets/Logo.png" alt="CAABMO Logo" class="hero-logo" />
          <h1 class="hero-title">Bienvenido a CAABMO</h1>
          <p class="hero-description">
            Cuerpo de Árbitros y Anotadores de Baloncesto de Miahuatlán, Oaxaca
          </p>
          <p class="hero-text">
            Consulta el calendario de partidos, conoce nuestros reglamentos y mantente informado
            sobre las actividades de la comisión.
          </p>
        </div>
      </section>

      <section class="info-cards">
        <div class="container">
          <h2 class="section-title">Información Rápida</h2>
          
          <div class="cards-grid">
            <Card class="info-card">
              <template #header>
                <div class="card-icon">
                  <i class="pi pi-calendar"></i>
                </div>
              </template>
              <template #title>
                <h3>Calendario de Partidos</h3>
              </template>
              <template #content>
                <p>Consulta los próximos partidos programados y los árbitros asignados.</p>
              </template>
              <template #footer>
                <Button 
                  label="Ver Calendario" 
                  icon="pi pi-arrow-right"
                  class="btn-primary"
                  @click="$router.push('/public/calendario')"
                />
              </template>
            </Card>

            <Card class="info-card">
              <template #header>
                <div class="card-icon">
                  <i class="pi pi-book"></i>
                </div>
              </template>
              <template #title>
                <h3>Reglamentos</h3>
              </template>
              <template #content>
                <p>Accede a los reglamentos oficiales y documentos de la FIBA.</p>
              </template>
              <template #footer>
                <Button 
                  label="Ver Reglamentos" 
                  icon="pi pi-arrow-right"
                  class="btn-primary"
                  @click="$router.push('/public/reglamentos')"
                />
              </template>
            </Card>

            <Card class="info-card">
              <template #header>
                <div class="card-icon">
                  <i class="pi pi-users"></i>
                </div>
              </template>
              <template #title>
                <h3>Quiénes Somos</h3>
              </template>
              <template #content>
                <p>Conoce nuestra misión, visión y los objetivos de la comisión.</p>
              </template>
              <template #footer>
                <Button 
                  label="Conocer Más" 
                  icon="pi pi-arrow-right"
                  class="btn-primary"
                  @click="$router.push('/public/nosotros')"
                />
              </template>
            </Card>
          </div>
        </div>
      </section>

      <section class="next-matches">
        <div class="container">
          <h2 class="section-title">Próximos Partidos</h2>
          
          <div v-if="loading" class="loading-state">
            <i class="pi pi-spin pi-spinner" style="font-size: 2rem"></i>
            <p>Cargando partidos...</p>
          </div>
          
          <div v-else-if="weeklyMatches.length > 0" class="weeks-container">
            <div 
              v-for="week in weeklyMatches" 
              :key="week.id"
              class="week-section"
            >
              <h3 class="week-title">
                <i class="pi pi-calendar"></i>
                {{ week.description }}
                <span v-if="week.is_current" class="current-badge">Semana Actual</span>
              </h3>
              
              <div class="matches-list">
                <div 
                  v-for="match in week.matches" 
                  :key="match.id"
                  class="match-card"
                >
                  <div class="match-header">
                    <span class="match-day">{{ match.day }}</span>
                    <span class="match-time">
                      <i class="pi pi-clock"></i>
                      {{ match.entry_time }}
                    </span>
                  </div>
                  
                  <h4 class="match-title">{{ match.game_title }}</h4>
                  
                  <div class="match-details">
                    <div class="detail-item">
                      <i class="pi pi-sign-out"></i>
                      <span><strong>Hora de salida:</strong> {{ match.exit_time }}</span>
                    </div>
                    
                    <div v-if="match.shirt_color" class="detail-item">
                      <i class="pi pi-tag"></i>
                      <span><strong>Playera:</strong> {{ match.shirt_color }}</span>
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
          </div>
          
          <div v-else class="empty-state">
            <i class="pi pi-calendar" style="font-size: 3rem; color: #9ca3af;"></i>
            <p>No hay partidos programados próximamente</p>
          </div>
        </div>
      </section>

      <!-- Forum Section -->
      <section class="forum-section">
        <div class="container">
          <h2 class="section-title">Foro CAABMO</h2>
          
          <div v-if="loadingForum" class="loading-state">
            <i class="pi pi-spin pi-spinner" style="font-size: 2rem"></i>
            <p>Cargando publicaciones...</p>
          </div>
          
          <div v-else-if="forumPosts.length > 0" class="forum-posts">
            <div 
              v-for="post in forumPosts" 
              :key="post.id"
              class="forum-post"
            >
              <h3 class="post-title">{{ post.title }}</h3>
              
              <img 
                v-if="post.image_url" 
                :src="`http://localhost:8000/${post.image_url}`" 
                :alt="post.title"
                class="post-image"
              />
              
              <p class="post-content">{{ post.content }}</p>
            </div>
          </div>
          
          <div v-else class="empty-state">
            <i class="pi pi-comment" style="font-size: 3rem; color: #9ca3af;"></i>
            <p>No hay publicaciones en el foro</p>
          </div>
        </div>
      </section>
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
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import PublicHeader from '@/components/PublicHeader.vue'
import Card from 'primevue/card'
import Button from 'primevue/button'
import { matchesService, weeksService } from '@/services/api'

const router = useRouter()
const weeklyMatches = ref([])
const loading = ref(false)
const forumPosts = ref([])
const loadingForum = ref(false)

const API_URL = 'http://localhost:8000'

const getStatusLabel = (status) => {
  const labels = {
    'pending': 'Pendiente',
    'confirmed': 'Confirmado',
    'rejected': 'Rechazado'
  }
  return labels[status] || status
}

const loadUpcomingMatches = async () => {
  loading.value = true
  try {
    // Obtener todas las semanas
    const weeks = await weeksService.getWeeks()
    
    // Para cada semana, obtener sus partidos
    const weeksWithMatches = await Promise.all(
      weeks.map(async (week) => {
        const matches = await matchesService.getMatches(week.id)
        return {
          ...week,
          matches: matches
        }
      })
    )
    
    // Filtrar solo las semanas que tienen partidos
    weeklyMatches.value = weeksWithMatches.filter(week => week.matches.length > 0)
  } catch (error) {
    console.error('Error al cargar partidos:', error)
  } finally {
    loading.value = false
  }
}

const loadForumPosts = async () => {
  loadingForum.value = true
  try {
    const response = await axios.get(`${API_URL}/about/`)
    forumPosts.value = response.data
  } catch (error) {
    console.error('Error al cargar publicaciones del foro:', error)
    forumPosts.value = []
  } finally {
    loadingForum.value = false
  }
}

onMounted(() => {
  loadUpcomingMatches()
  loadForumPosts()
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
}

/* Hero Section */
.hero-section {
  background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
  color: white;
  padding: 4rem 2rem;
  text-align: center;
}

.hero-content {
  max-width: 800px;
  margin: 0 auto;
}

.hero-logo {
  width: 120px;
  height: 120px;
  object-fit: cover;
  margin: 0 auto 1.5rem;
  display: block;
  border-radius: 50%;
  filter: drop-shadow(0 4px 6px rgba(0, 0, 0, 0.3));
}

.hero-title {
  font-size: 3rem;
  font-weight: 700;
  margin: 0 0 1rem 0;
}

.hero-description {
  font-size: 1.5rem;
  font-weight: 300;
  margin: 0 0 1.5rem 0;
  opacity: 0.95;
}

.hero-text {
  font-size: 1.125rem;
  line-height: 1.7;
  opacity: 0.9;
  margin: 0;
}

/* Info Cards Section */
.info-cards {
  padding: 4rem 2rem;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
}

.section-title {
  font-size: 2rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 2rem;
  text-align: center;
}

.cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.info-card {
  text-align: center;
  transition: transform 0.3s, box-shadow 0.3s;
}

.info-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
}

.card-icon {
  background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
  width: 80px;
  height: 80px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 2rem auto 1rem;
}

.card-icon i {
  font-size: 2rem;
  color: white;
}

.info-card :deep(.p-card-title) {
  font-size: 1.25rem;
  color: #1f2937;
}

.info-card :deep(.p-card-content) {
  color: #6b7280;
  line-height: 1.6;
}

.btn-primary {
  background: #ef4444;
  border: none;
  color: white;
  padding: 0.75rem 1.5rem;
  font-weight: 500;
}

.btn-primary:hover {
  background: #dc2626;
  transform: scale(1.05);
}

.btn-primary:hover {
  transform: scale(1.05);
}

/* Next Matches Section */
.next-matches {
  padding: 4rem 2rem;
  background: white;
}

.weeks-container {
  display: flex;
  flex-direction: column;
  gap: 3rem;
}

.week-section {
  border: 2px solid #e5e7eb;
  border-radius: 1rem;
  padding: 2rem;
  background: #fafafa;
}

.week-title {
  font-size: 1.75rem;
  font-weight: 700;
  color: #1f2937;
  margin: 0 0 1.5rem 0;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #ef4444;
}

.week-title i {
  color: #ef4444;
}

.current-badge {
  background: #ef4444;
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 1rem;
  font-size: 0.875rem;
  font-weight: 500;
  margin-left: auto;
}

.matches-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 1.5rem;
}

.match-card {
  background: white;
  border: 1px solid #e5e7eb;
  border-radius: 0.75rem;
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
  align-items: center;
  margin-bottom: 1rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid #e5e7eb;
}

.match-day {
  background: #ef4444;
  color: white;
  padding: 0.35rem 0.85rem;
  border-radius: 0.375rem;
  font-size: 0.875rem;
  font-weight: 600;
}

.match-time {
  color: #6b7280;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.match-title {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1f2937;
  margin: 0 0 1rem 0;
  line-height: 1.4;
}

.match-details {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #4b5563;
  font-size: 0.95rem;
}

.detail-item i {
  color: #ef4444;
  font-size: 1rem;
}

.referees-section {
  margin-top: 0.75rem;
  padding-top: 0.75rem;
  border-top: 1px solid #e5e7eb;
}

.referees-header {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #1f2937;
  margin-bottom: 0.75rem;
  font-size: 1rem;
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
  padding: 0.5rem 0.75rem;
  background: #f9fafb;
  border-radius: 0.375rem;
}

.referee-name {
  font-weight: 500;
  color: #1f2937;
  font-size: 0.9rem;
}

.referee-status {
  padding: 0.25rem 0.75rem;
  border-radius: 0.25rem;
  font-size: 0.75rem;
  font-weight: 600;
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

/* Forum Section */
.forum-section {
  padding: 4rem 2rem;
  background: #f9fafb;
}

.forum-posts {
  max-width: 800px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.forum-post {
  background: white;
  border-radius: 0.75rem;
  padding: 2rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  transition: all 0.3s;
  width: 100%;
}

.forum-post:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.post-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  margin: 0 0 1rem 0;
}

.post-image {
  width: 100%;
  max-height: 500px;
  object-fit: cover;
  border-radius: 0.5rem;
  margin-bottom: 1rem;
}

.post-content {
  font-size: 1.125rem;
  line-height: 1.8;
  color: #4b5563;
  margin: 0;
  white-space: pre-wrap;
}

.loading-state {
  text-align: center;
  padding: 3rem;
  color: #6b7280;
}

.loading-state p {
  margin-top: 1rem;
  font-size: 1.125rem;
}

.matches-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

.match-card {
  background: white;
  border: 1px solid #e5e7eb;
  border-radius: 0.5rem;
  padding: 1.5rem;
  transition: all 0.3s;
}

.match-card:hover {
  border-color: #ef4444;
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.2);
}

.match-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.match-day {
  background: #ef4444;
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 0.25rem;
  font-size: 0.875rem;
  font-weight: 500;
}

.match-time {
  color: #6b7280;
  font-weight: 500;
}

.match-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: #1f2937;
  margin: 0 0 1rem 0;
}

.match-details {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #6b7280;
  font-size: 0.875rem;
}

.detail-item i {
  color: #ef4444;
}

.empty-state {
  text-align: center;
  padding: 3rem;
  color: #6b7280;
}

.empty-state p {
  margin-top: 1rem;
  font-size: 1.125rem;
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
  .hero-title {
    font-size: 2rem;
  }
  
  .hero-description {
    font-size: 1.25rem;
  }
  
  .cards-grid {
    grid-template-columns: 1fr;
  }
  
  .matches-list {
    grid-template-columns: 1fr;
  }
}
</style>
