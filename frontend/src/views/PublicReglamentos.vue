<template>
  <div class="public-page">
    <PublicHeader />
    
    <main class="main-content">
      <div class="container">
        <h1 class="page-title">Reglamentos y Documentos</h1>
        
        <div v-if="loading" class="loading-state">
          <i class="pi pi-spin pi-spinner" style="font-size: 2rem"></i>
          <p>Cargando documentos...</p>
        </div>

        <div v-else class="content-grid">
          <!-- Reglamentos Section -->
          <div class="docs-section">
            <h2 class="section-title">
              <i class="pi pi-book"></i>
              Reglamentos Oficiales
            </h2>
            
            <div v-if="reglamentos.length > 0" class="docs-list">
              <div 
                v-for="reglamento in reglamentos" 
                :key="reglamento.id"
                class="doc-card"
              >
                <div class="doc-icon">
                  <i class="pi pi-file-pdf"></i>
                </div>
                <div class="doc-info">
                  <h3 class="doc-title">{{ reglamento.name }}</h3>
                </div>
                <Button 
                  label="Ver" 
                  icon="pi pi-eye"
                  class="btn-view"
                  @click="viewDocument(reglamento)"
                />
              </div>
            </div>
            
            <div v-else class="empty-message">
              <p>No hay reglamentos disponibles</p>
            </div>
          </div>

          <!-- Documentos Section -->
          <div class="docs-section">
            <h2 class="section-title">
              <i class="pi pi-file"></i>
              Documentos de Apoyo
            </h2>
            
            <div v-if="documentos.length > 0" class="docs-list">
              <div 
                v-for="documento in documentos" 
                :key="documento.id"
                class="doc-card"
              >
                <div class="doc-icon">
                  <i class="pi pi-file-pdf"></i>
                </div>
                <div class="doc-info">
                  <h3 class="doc-title">{{ documento.name }}</h3>
                </div>
                <Button 
                  label="Ver" 
                  icon="pi pi-eye"
                  class="btn-view"
                  @click="viewDocument(documento)"
                />
              </div>
            </div>
            
            <div v-else class="empty-message">
              <p>No hay documentos disponibles</p>
            </div>
          </div>
        </div>
      </div>
    </main>

    <footer class="public-footer">
      <div class="container">
        <p>&copy; 2025 CAABMO - Comisión de Árbitros de Baloncesto de Morelos</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import PublicHeader from '@/components/PublicHeader.vue'
import Button from 'primevue/button'
import { resourcesService } from '@/services/api'

const loading = ref(false)
const reglamentos = ref([])
const documentos = ref([])

const loadResources = async () => {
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
    
    documentos.value = resources
      .filter(r => r.type === 'documento')
      .map(r => ({
        id: r.id,
        name: r.title,
        fileUrl: r.file_url
      }))
  } catch (error) {
    console.error('Error al cargar recursos:', error)
  } finally {
    loading.value = false
  }
}

const viewDocument = (document) => {
  const fileUrl = `http://localhost:8000/${document.fileUrl}`
  const fileName = document.fileUrl.toLowerCase()
  
  if (fileName.endsWith('.pdf')) {
    window.open(fileUrl, '_blank')
  } else if (fileName.endsWith('.doc') || fileName.endsWith('.docx')) {
    const viewerUrl = `https://docs.google.com/viewer?url=${encodeURIComponent(fileUrl)}&embedded=true`
    window.open(viewerUrl, '_blank')
  } else {
    window.open(fileUrl, '_blank')
  }
}

onMounted(() => {
  loadResources()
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
  margin-bottom: 3rem;
  text-align: center;
}

.loading-state {
  text-align: center;
  padding: 4rem 2rem;
  color: #6b7280;
}

.loading-state p {
  margin-top: 1rem;
  font-size: 1.125rem;
}

.content-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 3rem;
}

.docs-section {
  background: white;
  border-radius: 0.75rem;
  padding: 2rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.section-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.section-title i {
  font-size: 1.75rem;
  color: #ef4444;
}

.docs-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.doc-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1.25rem;
  background: #f9fafb;
  border: 1px solid #e5e7eb;
  border-radius: 0.5rem;
  transition: all 0.3s;
}

.doc-card:hover {
  border-color: #ef4444;
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.2);
}

.doc-icon {
  width: 50px;
  height: 50px;
  background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
  border-radius: 0.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.doc-icon i {
  font-size: 1.5rem;
  color: white;
}

.doc-info {
  flex: 1;
}

.doc-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #1f2937;
  margin: 0;
}

.btn-view {
  background: #ef4444;
  border: none;
  color: white;
  padding: 0.625rem 1.25rem;
  font-weight: 500;
}

.btn-view:hover {
  background: #dc2626;
  transform: scale(1.05);
}

.btn-view:hover {
  transform: scale(1.05);
}

.empty-message {
  text-align: center;
  padding: 3rem;
  color: #6b7280;
}

.empty-message p {
  font-size: 1.125rem;
}

.public-footer {
  background: #1f2937;
  color: white;
  padding: 2rem;
  text-align: center;
  margin-top: auto;
}

.public-footer p {
  margin: 0;
  opacity: 0.9;
}

@media (max-width: 768px) {
  .page-title {
    font-size: 2rem;
  }
  
  .doc-card {
    flex-direction: column;
    text-align: center;
  }
  
  .doc-info {
    text-align: center;
  }
}
</style>
