import { createRouter, createWebHistory } from 'vue-router'
import Login from '@/views/Login.vue'
import Dashboard from '@/views/Dashboard.vue'
import QuienesSomosAdmin from '@/views/QuienesSomosAdmin.vue'
import Reglamento from '@/views/Reglamento.vue'
import RolArbitros from '@/views/RolArbitros.vue'
import Documentos from '@/views/Documentos.vue'
import Usuarios from '@/views/Usuarios.vue'
import Profile from '@/views/Profile.vue'
import PublicHome from '@/views/PublicHome.vue'
import PublicCalendar from '@/views/PublicCalendar.vue'
import PublicReglamentos from '@/views/PublicReglamentos.vue'
import PublicNosotros from '@/views/PublicNosotros.vue'

const routes = [
  {
    path: '/',
    redirect: '/public'
  },
  // Public Routes
  {
    path: '/public',
    name: 'PublicHome',
    component: PublicHome,
    meta: { requiresAuth: false }
  },
  {
    path: '/public/calendario',
    name: 'PublicCalendar',
    component: PublicCalendar,
    meta: { requiresAuth: false }
  },
  {
    path: '/public/reglamentos',
    name: 'PublicReglamentos',
    component: PublicReglamentos,
    meta: { requiresAuth: false }
  },
  {
    path: '/public/nosotros',
    name: 'PublicNosotros',
    component: PublicNosotros,
    meta: { requiresAuth: false }
  },
  // Auth Routes
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: { requiresAuth: false }
  },
  // Protected Routes
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard,
    meta: { requiresAuth: true }
  },
  {
    path: '/quienes-somos',
    name: 'QuienesSomos',
    component: QuienesSomosAdmin,
    meta: { requiresAuth: true }
  },
  {
    path: '/reglamento',
    name: 'Reglamento',
    component: Reglamento,
    meta: { requiresAuth: true }
  },
  {
    path: '/rol-arbitros',
    name: 'RolArbitros',
    component: RolArbitros,
    meta: { requiresAuth: true }
  },
  {
    path: '/documentos',
    name: 'Documentos',
    component: Documentos,
    meta: { requiresAuth: true }
  },
  {
    path: '/usuarios',
    name: 'Usuarios',
    component: Usuarios,
    meta: { requiresAuth: true }
  },
  {
    path: '/profile',
    name: 'Profile',
    component: Profile,
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Guardia de navegación global
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('isAuthenticated')
  
  if (to.meta.requiresAuth && !isAuthenticated) {
    // Si la ruta requiere autenticación y el usuario no está autenticado
    next('/login')
  } else if (to.path === '/login' && isAuthenticated) {
    // Si el usuario está autenticado e intenta acceder al login
    next('/dashboard')
  } else {
    next()
  }
})

export default router
