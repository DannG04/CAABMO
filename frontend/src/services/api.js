import axios from 'axios'

// Configuración base de axios
const api = axios.create({
  baseURL: 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json'
  }
})

// Interceptor para agregar token a las peticiones
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Auth Service
export const authService = {
  async login(username, password) {
    const response = await api.post('/auth/login', { username, password })
    return response.data
  },
  
  async register(userData) {
    const response = await api.post('/auth/register', userData)
    return response.data
  }
}

// Users Service
export const usersService = {
  async getUsers() {
    const response = await api.get('/users')
    return response.data
  },
  
  async getUser(id) {
    const response = await api.get(`/users/${id}`)
    return response.data
  },
  
  async createUser(userData) {
    const response = await api.post('/users', userData)
    return response.data
  },
  
  async updateUser(id, userData) {
    const response = await api.put(`/users/${id}`, userData)
    return response.data
  },
  
  async deleteUser(id) {
    await api.delete(`/users/${id}`)
  },
  
  async getUsersByRole(role) {
    const response = await api.get(`/users/role/${role}`)
    return response.data
  }
}

// Weeks Service
export const weeksService = {
  async getWeeks() {
    const response = await api.get('/weeks')
    return response.data
  },
  
  async getCurrentWeek() {
    const response = await api.get('/weeks/current')
    return response.data
  },
  
  async getWeek(id) {
    const response = await api.get(`/weeks/${id}`)
    return response.data
  },
  
  async createWeek(weekData) {
    const response = await api.post('/weeks', weekData)
    return response.data
  },
  
  async updateWeek(id, weekData) {
    const response = await api.put(`/weeks/${id}`, weekData)
    return response.data
  },
  
  async deleteWeek(id) {
    await api.delete(`/weeks/${id}`)
  }
}

// Matches Service
export const matchesService = {
  async getMatches(weekId = null, day = null) {
    const params = {}
    if (weekId) params.week_id = weekId
    if (day) params.day = day
    const response = await api.get('/matches', { params })
    return response.data
  },
  
  async getMatch(id) {
    const response = await api.get(`/matches/${id}`)
    return response.data
  },
  
  async createMatch(matchData) {
    const response = await api.post('/matches', matchData)
    return response.data
  },
  
  async updateMatch(id, matchData) {
    const response = await api.put(`/matches/${id}`, matchData)
    return response.data
  },
  
  async deleteMatch(id) {
    await api.delete(`/matches/${id}`)
  },
  
  async getRefereeMatches(userId) {
    const response = await api.get(`/matches/referee/${userId}`)
    return response.data
  }
}

// Resources Service
export const resourcesService = {
  async getResources(type = null) {
    const params = type ? { resource_type: type } : {}
    const response = await api.get('/resources', { params })
    return response.data
  },
  
  async getResource(id) {
    const response = await api.get(`/resources/${id}`)
    return response.data
  },
  
  async uploadResource(title, resourceType, file) {
    const formData = new FormData()
    formData.append('title', title)
    formData.append('resource_type', resourceType)
    formData.append('file', file)
    
    const response = await api.post('/resources/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    return response.data
  },
  
  async replaceResource(id, file) {
    const formData = new FormData()
    formData.append('file', file)
    
    const response = await api.put(`/resources/${id}`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    return response.data
  },
  
  async deleteResource(id) {
    await api.delete(`/resources/${id}`)
  }
}

export default api
