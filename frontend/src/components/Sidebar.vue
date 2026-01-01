<template>
  <aside class="sidebar">
    <!-- Logo Section -->
    <div class="logo-section">
      <img src="@/assets/pelota-de-baloncesto.png" alt="Basketball" class="logo-icon" />
      <span class="logo-text">CAABMO</span>
    </div>
    
    <!-- Navigation Menu -->
    <nav class="nav-menu">
      <router-link 
        to="/dashboard" 
        class="nav-item"
        active-class="nav-item-active"
      >
        <i class="pi pi-chart-line"></i>
        <span>Dashboard</span>
      </router-link>

      <router-link 
        to="/quienes-somos" 
        class="nav-item"
        active-class="nav-item-active"
      >
        <i class="pi pi-info-circle"></i>
        <span>¿Quienes Somos?</span>
      </router-link>

      <router-link 
        to="/reglamento" 
        class="nav-item"
        active-class="nav-item-active"
      >
        <i class="pi pi-book"></i>
        <span>Reglamento</span>
      </router-link>

      <router-link 
        to="/rol-arbitros" 
        class="nav-item"
        active-class="nav-item-active"
      >
        <i class="pi pi-calendar"></i>
        <span>Rol de Árbitros</span>
      </router-link>

      <router-link 
        to="/documentos" 
        class="nav-item"
        active-class="nav-item-active"
      >
        <i class="pi pi-file"></i>
        <span>Documentos</span>
      </router-link>

      <router-link 
        to="/usuarios" 
        class="nav-item"
        active-class="nav-item-active"
      >
        <i class="pi pi-users"></i>
        <span>Gestionar Usuarios</span>
      </router-link>
    </nav>
  </aside>
</template>

<script setup>
// No se necesita lógica aquí
</script>

<style scoped>
.sidebar {
  position: fixed;
  left: 0;
  top: 0;
  width: 250px;
  height: 100vh;
  background: #2d3748;
  display: flex;
  flex-direction: column;
  box-shadow: 2px 0 10px rgba(0, 0, 0, 0.1);
  z-index: 100;
  overflow-y: auto;
}

@media (max-width: 1024px) {
  .sidebar {
    transform: translateX(-100%);
    transition: transform 0.3s ease;
  }
}

.logo-section {
  padding: 24px 20px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  gap: 12px;
  background: #1a202c;
}

.logo-icon {
  width: 32px;
  height: 32px;
  object-fit: contain;
}

.logo-text {
  font-size: 20px;
  font-weight: 700;
  color: white;
  letter-spacing: 1px;
}

.nav-menu {
  flex: 1;
  padding: 16px 0;
  overflow-y: auto;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 24px;
  color: rgba(255, 255, 255, 0.7);
  text-decoration: none;
  font-size: 14px;
  transition: all 0.2s ease;
  cursor: pointer;
  border-left: 3px solid transparent;
}

.nav-item i {
  font-size: 18px;
  width: 20px;
  text-align: center;
}

.nav-item:hover {
  background: rgba(255, 255, 255, 0.05);
  color: white;
}

.nav-item-active {
  background: rgba(239, 68, 68, 0.1);
  color: white;
  border-left-color: #ef4444;
}

.logout-section {
  padding: 16px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.logout-button {
  display: flex;
  align-items: center;
  gap: 12px;
  width: 100%;
  padding: 12px 16px;
  background: transparent;
  border: none;
  color: rgba(255, 255, 255, 0.6);
  font-size: 14px;
  cursor: pointer;
  transition: all 0.2s ease;
  border-radius: 6px;
}

.logout-button i {
  font-size: 18px;
}

.logout-button:hover {
  background: rgba(239, 68, 68, 0.1);
  color: #ef4444;
}
</style>
