<template>
  <div class="public-page">
    <PublicHeader />
    
    <main class="main-content">
      <div class="container">
        <h1 class="page-title">Quiénes Somos</h1>
        
        <div class="content-sections">
          <!-- Misión (siempre visible) -->
          <section class="info-section">
            <div class="section-icon">
              <i class="pi pi-flag"></i>
            </div>
            <h2 class="section-title">Misión</h2>
            <p class="section-text">{{ missionText }}</p>
          </section>

          <!-- Visión (siempre visible) -->
          <section class="info-section">
            <div class="section-icon">
              <i class="pi pi-eye"></i>
            </div>
            <h2 class="section-title">Visión</h2>
            <p class="section-text">{{ visionText }}</p>
          </section>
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
import { ref, onMounted } from 'vue'
import PublicHeader from '@/components/PublicHeader.vue'

const missionText = ref('Formar y certificar árbitros y anotadores de baloncesto de alto nivel en Miahuatlán, Oaxaca, promoviendo los valores del deporte, la ética profesional y el respeto por las reglas del juego. Trabajamos para garantizar que cada partido sea arbitrado con profesionalismo e imparcialidad.')
const visionText = ref('Ser reconocidos como el cuerpo de árbitros y anotadores de baloncesto líder en Oaxaca, distinguiéndonos por la excelencia en la formación de nuestros miembros, el uso de tecnología en la capacitación y la promoción de los más altos estándares de arbitraje a nivel regional y nacional.')

// Load mission and vision from localStorage
const loadMissionVision = () => {
  const mission = localStorage.getItem('caabmo_mission')
  const vision = localStorage.getItem('caabmo_vision')
  
  if (mission) missionText.value = mission
  if (vision) visionText.value = vision
}

onMounted(() => {
  loadMissionVision()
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
  max-width: 900px;
  margin: 0 auto;
}

.page-title {
  font-size: 2.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 3rem;
  text-align: center;
}

.content-sections {
  display: flex;
  flex-direction: column;
  gap: 2.5rem;
}

.info-section {
  background: white;
  border-radius: 0.75rem;
  padding: 2.5rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.section-icon {
  width: 70px;
  height: 70px;
  background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 1.5rem;
}

.section-icon i {
  font-size: 2rem;
  color: white;
}

.section-title {
  font-size: 1.75rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1.5rem;
  text-align: center;
}

.section-image {
  width: 100%;
  max-width: 600px;
  height: auto;
  border-radius: 0.5rem;
  margin: 0 auto 1.5rem;
  display: block;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.section-text {
  font-size: 1.125rem;
  line-height: 1.8;
  color: #4b5563;
  text-align: justify;
  margin: 0;
  white-space: pre-wrap;
}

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
  .main-content {
    padding: 2rem 1rem;
  }
  
  .page-title {
    font-size: 2rem;
  }
  
  .info-section {
    padding: 1.5rem;
  }
  
  .section-title {
    font-size: 1.5rem;
  }
  
  .section-text {
    font-size: 1rem;
    text-align: left;
  }
  
  .section-image {
    max-width: 100%;
  }
}
</style>
