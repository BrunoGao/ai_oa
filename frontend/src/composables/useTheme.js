import { ref, watch } from 'vue'

const THEME_KEY = 'app-theme'
const savedTheme = localStorage.getItem(THEME_KEY) || 'dark'
const isDark = ref(savedTheme === 'dark')

export function useTheme() {
  const toggleTheme = () => {
    isDark.value = !isDark.value
  }

  const setTheme = (theme) => {
    isDark.value = theme === 'dark'
  }

  // Watch for theme changes and save to localStorage
  watch(isDark, (newValue) => {
    const theme = newValue ? 'dark' : 'light'
    localStorage.setItem(THEME_KEY, theme)

    // Apply theme class to document
    if (newValue) {
      document.documentElement.classList.add('dark')
      document.documentElement.classList.remove('light')
    } else {
      document.documentElement.classList.add('light')
      document.documentElement.classList.remove('dark')
    }
  }, { immediate: true })

  return {
    isDark,
    toggleTheme,
    setTheme
  }
}
