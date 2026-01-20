import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useSystemStore = defineStore('system', () => {
  const systemName = ref('超威云图') // Default system name
  const systemLogo = ref('') // Base64 or URL of the logo

  const setSystemName = (name) => {
    systemName.value = name
  }

  const setSystemLogo = (logo) => {
    systemLogo.value = logo
  }

  return {
    systemName,
    systemLogo,
    setSystemName,
    setSystemLogo
  }
}, {
  persist: true // If using pinia-plugin-persistedstate, but for now we'll rely on simple state
})