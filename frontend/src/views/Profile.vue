<template>
  <div class="dashboard-container">
    <Sidebar />
    
    <div class="main-content">
      <!-- Header -->
      <header class="dashboard-header">
        <div class="header-content">
          <h1 class="header-title">Mi Perfil</h1>
        </div>
      </header>

      <!-- Main Content -->
      <main class="dashboard-main">
        <div class="profile-grid">
          <!-- Foto de perfil -->
          <div class="profile-card-wrapper">
            <div class="profile-card">
              <div class="profile-photo-section">
                <div class="photo-container">
                  <img 
                    v-if="user.profile_image" 
                    :src="`http://localhost:8000${user.profile_image}`" 
                    alt="Foto de perfil"
                    class="profile-photo"
                  />
                  <div v-else class="profile-photo-placeholder">
                    <i class="pi pi-user"></i>
                  </div>
                </div>
                
                <h3 class="profile-name">{{ user.full_name }}</h3>
                <p class="profile-username">@{{ user.username }}</p>
                <span class="profile-role">{{ user.role === 'admin' ? 'Administrador' : 'Árbitro' }}</span>
                
                <Button 
                  label="Cambiar Foto" 
                  icon="pi pi-camera"
                  class="btn-change-photo"
                  @click="$refs.fileInput.click()"
                />
                <input 
                  type="file" 
                  ref="fileInput" 
                  class="hidden" 
                  accept="image/*"
                  @change="uploadPhoto"
                />
              </div>
            </div>
          </div>
          
          <!-- Información personal -->
          <div class="profile-info-wrapper">
            <div class="info-card">
              <h2 class="card-title">
                <i class="pi pi-user"></i>
                Información Personal
              </h2>
              
              <div class="form-grid">
                <div class="form-field">
                  <label class="field-label">Nombre Completo</label>
                  <InputText 
                    v-model="profileForm.full_name" 
                    class="w-full"
                    placeholder="Tu nombre completo"
                  />
                </div>
                
                <div class="form-field">
                  <label class="field-label">Teléfono</label>
                  <InputText 
                    v-model="profileForm.phone" 
                    class="w-full"
                    placeholder="Ej: 555-1234"
                  />
                </div>
                
                <div class="form-field full-width">
                  <label class="field-label">Dirección</label>
                  <Textarea 
                    v-model="profileForm.address" 
                    rows="3" 
                    class="w-full"
                    placeholder="Tu dirección completa"
                  />
                </div>
              </div>
              
              <div class="form-actions">
                <Button 
                  label="Guardar Cambios" 
                  icon="pi pi-check"
                  class="btn-save"
                  @click="updateProfile"
                  :loading="loading"
                />
              </div>
            </div>
            
            <!-- Cambiar contraseña -->
            <div class="info-card">
              <h2 class="card-title">
                <i class="pi pi-lock"></i>
                Cambiar Contraseña
              </h2>
              
              <div class="form-grid">
                <div class="form-field full-width">
                  <label class="field-label">Contraseña Actual</label>
                  <Password 
                    v-model="passwordForm.current_password" 
                    :feedback="false"
                    toggleMask
                    class="w-full"
                    inputClass="w-full"
                    placeholder="Ingresa tu contraseña actual"
                  />
                </div>
                
                <div class="form-field">
                  <label class="field-label">Nueva Contraseña</label>
                  <Password 
                    v-model="passwordForm.new_password" 
                    toggleMask
                    class="w-full"
                    inputClass="w-full"
                    placeholder="Ingresa tu nueva contraseña"
                  />
                </div>
                
                <div class="form-field">
                  <label class="field-label">Confirmar Nueva Contraseña</label>
                  <Password 
                    v-model="passwordConfirm" 
                    :feedback="false"
                    toggleMask
                    class="w-full"
                    inputClass="w-full"
                    placeholder="Confirma tu nueva contraseña"
                  />
                </div>
              </div>
              
              <div class="form-actions">
                <Button 
                  label="Cambiar Contraseña" 
                  icon="pi pi-key"
                  class="btn-password"
                  @click="changePassword"
                  :loading="loadingPassword"
                />
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import Sidebar from '../components/Sidebar.vue';
import Button from 'primevue/button';
import InputText from 'primevue/inputtext';
import Textarea from 'primevue/textarea';
import Password from 'primevue/password';
import { useToast } from 'primevue/usetoast';
import api from '../services/api';

const router = useRouter();
const toast = useToast();

const user = ref({
  id: null,
  full_name: '',
  username: '',
  role: '',
  phone: '',
  address: '',
  profile_image: null
});

const profileForm = ref({
  full_name: '',
  phone: '',
  address: ''
});

const passwordForm = ref({
  current_password: '',
  new_password: ''
});

const passwordConfirm = ref('');
const loading = ref(false);
const loadingPassword = ref(false);

onMounted(async () => {
  await loadProfile();
});

const loadProfile = async () => {
  try {
    const userData = JSON.parse(localStorage.getItem('user'));
    const response = await api.get(`/users/me/profile?user_id=${userData.id}`);
    user.value = response.data;
    
    profileForm.value = {
      full_name: user.value.full_name,
      phone: user.value.phone || '',
      address: user.value.address || ''
    };
  } catch (error) {
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'No se pudo cargar el perfil',
      life: 3000
    });
  }
};

const updateProfile = async () => {
  loading.value = true;
  try {
    const userData = JSON.parse(localStorage.getItem('user'));
    await api.put(`/users/me/profile?user_id=${userData.id}`, profileForm.value);
    
    toast.add({
      severity: 'success',
      summary: 'Éxito',
      detail: 'Perfil actualizado correctamente',
      life: 3000
    });
    
    await loadProfile();
  } catch (error) {
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: error.response?.data?.detail || 'Error al actualizar el perfil',
      life: 3000
    });
  } finally {
    loading.value = false;
  }
};

const changePassword = async () => {
  if (passwordForm.value.new_password !== passwordConfirm.value) {
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'Las contraseñas no coinciden',
      life: 3000
    });
    return;
  }
  
  if (passwordForm.value.new_password.length < 6) {
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: 'La contraseña debe tener al menos 6 caracteres',
      life: 3000
    });
    return;
  }
  
  loadingPassword.value = true;
  try {
    const userData = JSON.parse(localStorage.getItem('user'));
    await api.put(`/users/me/password?user_id=${userData.id}`, passwordForm.value);
    
    toast.add({
      severity: 'success',
      summary: 'Éxito',
      detail: 'Contraseña cambiada correctamente',
      life: 3000
    });
    
    passwordForm.value = {
      current_password: '',
      new_password: ''
    };
    passwordConfirm.value = '';
  } catch (error) {
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: error.response?.data?.detail || 'Error al cambiar la contraseña',
      life: 3000
    });
  } finally {
    loadingPassword.value = false;
  }
};

const uploadPhoto = async (event) => {
  const file = event.target.files[0];
  if (!file) return;
  
  const formData = new FormData();
  formData.append('file', file);
  
  try {
    const userData = JSON.parse(localStorage.getItem('user'));
    const response = await api.post(`/users/me/upload-photo?user_id=${userData.id}`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });
    
    toast.add({
      severity: 'success',
      summary: 'Éxito',
      detail: 'Foto actualizada correctamente',
      life: 3000
    });
    
    await loadProfile();
  } catch (error) {
    toast.add({
      severity: 'error',
      summary: 'Error',
      detail: error.response?.data?.detail || 'Error al subir la foto',
      life: 3000
    });
  }
};
</script>

<style scoped>
/* Container */
.dashboard-container {
  min-height: 100vh;
  background-color: #f3f4f6;
  display: flex;
  width: 100%;
}

.main-content {
  margin-left: 250px;
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  width: calc(100% - 250px);
}

/* Header */
.dashboard-header {
  background: white;
  border-bottom: 1px solid #e5e7eb;
  padding: 1.5rem 2rem;
  position: sticky;
  top: 0;
  z-index: 10;
}

.header-content {
  display: flex;
  justify-content: center;
  align-items: center;
}

.header-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1e293b;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* Main Content */
.dashboard-main {
  padding: 2rem;
  flex: 1;
}

.profile-grid {
  display: grid;
  grid-template-columns: 350px 1fr;
  gap: 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

/* Profile Card */
.profile-card-wrapper {
  height: fit-content;
  position: sticky;
  top: 100px;
}

.profile-card {
  background: white;
  border-radius: 0.75rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.profile-photo-section {
  padding: 2rem;
  text-align: center;
  background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
  color: white;
}

.photo-container {
  margin-bottom: 1.5rem;
}

.profile-photo {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  object-fit: cover;
  border: 4px solid white;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  margin: 0 auto;
  display: block;
}

.profile-photo-placeholder {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
  border: 4px solid white;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.profile-photo-placeholder i {
  font-size: 3rem;
  color: white;
}

.profile-name {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 0.5rem;
  color: white;
}

.profile-username {
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.875rem;
  margin-bottom: 0.5rem;
}

.profile-role {
  display: inline-block;
  padding: 0.375rem 0.875rem;
  background: rgba(239, 68, 68, 0.9);
  color: white;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 1.5rem;
}

.btn-change-photo {
  background: white !important;
  color: #1e293b !important;
  border: none !important;
  width: 100%;
  padding: 0.75rem !important;
  font-weight: 600;
}

.btn-change-photo:hover {
  background: #f8fafc !important;
}

/* Info Cards */
.profile-info-wrapper {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.info-card {
  background: white;
  border-radius: 0.75rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  padding: 2rem;
}

.card-title {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #f1f5f9;
}

.card-title i {
  color: #ef4444;
  font-size: 1.5rem;
}

/* Form */
.form-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.5rem;
}

.form-field {
  display: flex;
  flex-direction: column;
}

.form-field.full-width {
  grid-column: span 2;
}

.field-label {
  font-size: 0.875rem;
  font-weight: 600;
  color: #334155;
  margin-bottom: 0.5rem;
}

.form-actions {
  margin-top: 2rem;
  display: flex;
  justify-content: flex-end;
}

.btn-save {
  background: #ef4444 !important;
  border-color: #ef4444 !important;
  padding: 0.75rem 2rem !important;
  font-weight: 600;
}

.btn-save:hover {
  background: #dc2626 !important;
  border-color: #dc2626 !important;
}

.btn-password {
  background: #1e293b !important;
  border-color: #1e293b !important;
  padding: 0.75rem 2rem !important;
  font-weight: 600;
}

.btn-password:hover {
  background: #334155 !important;
  border-color: #334155 !important;
}

/* PrimeVue Overrides */
:deep(.p-password) {
  width: 100%;
}

:deep(.p-password input) {
  width: 100%;
}

:deep(.p-inputtext),
:deep(.p-textarea) {
  width: 100%;
  border: 1px solid #e2e8f0;
  border-radius: 0.5rem;
  padding: 0.75rem;
  font-size: 0.875rem;
  transition: all 0.2s;
}

:deep(.p-inputtext:focus),
:deep(.p-textarea:focus) {
  border-color: #ef4444;
  box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.1);
}

/* Responsive */
@media (max-width: 1024px) {
  .main-content {
    margin-left: 0;
  }
  
  .profile-grid {
    grid-template-columns: 1fr;
  }
  
  .profile-card-wrapper {
    position: relative;
    top: 0;
  }
  
  .form-grid {
    grid-template-columns: 1fr;
  }
  
  .form-field.full-width {
    grid-column: span 1;
  }
}
</style>
