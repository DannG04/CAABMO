<template>
  <header class="public-header">
    <div class="header-container">
      <div class="logo-section">
        <img src="@/assets/Logo.png" alt="CAABMO Logo" class="logo-image" />
        <div class="logo-text-container">
          <h1 class="logo-text">CAABMO</h1>
          <p class="logo-subtitle">Cuerpo de Árbitros y Anotadores de Baloncesto</p>
        </div>
      </div>
      
      <nav class="nav-menu">
        <router-link to="/public" class="nav-link">Inicio</router-link>
        <router-link to="/public/calendario" class="nav-link">Calendario</router-link>
        <router-link to="/public/reglamentos" class="nav-link">Reglamentos</router-link>
        <router-link to="/public/nosotros" class="nav-link">Quiénes Somos</router-link>
        <router-link to="/login" class="nav-link login-link">
          <i class="pi pi-sign-in"></i>
          Acceso Árbitros
        </router-link>
      </nav>
    </div>
  </header>
</template>

<script setup>
</script>

<style scoped>
.public-header {
  background: #1e293b;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 1.5rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo-section {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.logo-image {
  width: 60px;
  height: 60px;
  object-fit: cover;
  border-radius: 50%;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

.logo-text-container {
  display: flex;
  flex-direction: column;
}

.logo-text {
  font-size: 2rem;
  font-weight: 700;
  color: white;
  margin: 0;
  letter-spacing: 0.05em;
}

.logo-subtitle {
  font-size: 0.75rem;
  color: rgba(255, 255, 255, 0.9);
  margin: 0;
  margin-top: 0.25rem;
}

.nav-menu {
  display: flex;
  gap: 2rem;
  align-items: center;
}

.nav-link {
  color: white;
  text-decoration: none;
  font-weight: 500;
  font-size: 0.95rem;
  transition: all 0.3s;
  padding: 0.5rem 1rem;
  border-radius: 0.375rem;
}

.nav-link:hover {
  background: rgba(255, 255, 255, 0.1);
  transform: translateY(-1px);
}

.nav-link.router-link-active {
  background: rgba(255, 255, 255, 0.2);
}

.login-link {
  background: rgba(255, 255, 255, 0.15);
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.login-link:hover {
  background: rgba(255, 255, 255, 0.25);
}

@media (max-width: 768px) {
  .header-container {
    flex-direction: column;
    gap: 1rem;
  }
  
  .nav-menu {
    flex-wrap: wrap;
    justify-content: center;
    gap: 1rem;
  }
  
  .nav-link {
    font-size: 0.875rem;
    padding: 0.375rem 0.75rem;
  }
}
</style>
