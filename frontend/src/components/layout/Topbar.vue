<template>
  <header class="sticky top-0 z-20 backdrop-blur-xl border-b shadow-sm transition-colors duration-300"
          :class="isDark ? 'bg-slate-900/30 border-purple-500/20' : 'bg-white/30 border-purple-500/15'"
          :style="isDark
            ? 'backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); box-shadow: inset 0 1px 0 0 rgba(139, 92, 246, 0.2), 0 4px 24px rgba(0, 0, 0, 0.4);'
            : 'backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); box-shadow: inset 0 1px 0 0 rgba(139, 92, 246, 0.1), 0 4px 24px rgba(0, 0, 0, 0.05);'">
    <div class="px-8 py-3 flex items-center justify-between">
      <!-- Welcome Section (more compact) -->
      <div>
        <h2 class="text-h2 transition-colors"
            :class="isDark ? 'text-white/90' : 'text-gray-800'">{{ greeting }}</h2>
        <p class="text-caption transition-colors"
           :class="isDark ? 'text-white/50' : 'text-gray-500'">{{ currentDate }}</p>
      </div>

      <!-- Right Section -->
      <div class="flex items-center gap-3">
        <!-- Search Bar (with glassmorphic effect) -->
        <div class="relative">
          <input
            type="text"
            :placeholder="$t('common.search')"
            class="w-64 pl-10 pr-4 py-2 backdrop-blur-sm border rounded-xl focus:outline-none focus:ring-2 focus:ring-purple-500/50 focus:border-purple-500 transition-all text-sm"
            :class="isDark
              ? 'bg-slate-800/50 border-purple-500/20 placeholder:text-white/40 text-white/80'
              : 'bg-white/50 border-purple-500/15 placeholder:text-gray-400 text-gray-700'"
            style="backdrop-filter: blur(4px); -webkit-backdrop-filter: blur(4px);"
            v-model="searchQuery"
          />
          <svg
            class="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 transition-colors"
            :class="isDark ? 'text-white/40' : 'text-gray-400'"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"
            />
          </svg>
        </div>

        <!-- Theme Toggle -->
        <button
          @click="toggleTheme"
          class="relative p-2 rounded-lg transition-all group"
          :class="isDark ? 'text-white/60 hover:text-white hover:bg-white/10' : 'text-gray-600 hover:text-gray-900 hover:bg-gray-200/60'"
          :title="isDark ? $t('common.light') : $t('common.dark')"
        >
          <svg v-if="isDark" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                  d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" />
          </svg>
          <svg v-else class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                  d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
          </svg>
        </button>

        <!-- Language Toggle -->
        <button
          @click="toggleLanguage"
          class="px-3 py-1.5 rounded-lg transition-all text-xs font-bold"
          :class="isDark ? 'text-white/60 hover:text-white hover:bg-white/10' : 'text-gray-600 hover:text-gray-900 hover:bg-gray-200/60'"
          :title="$t('common.language')"
        >
          {{ locale === 'zh' ? '中' : 'EN' }}
        </button>

        <!-- Notification Icon (with animated badge) -->
        <button class="relative p-2 rounded-lg transition-all"
                :class="isDark ? 'text-white/60 hover:text-white hover:bg-white/10' : 'text-gray-600 hover:text-gray-900 hover:bg-gray-200/60'">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9"
            />
          </svg>
          <span class="notification-badge absolute top-1 right-1 w-2 h-2 rounded-full"></span>
        </button>

        <!-- User Avatar with Dropdown -->
        <div class="relative">
          <button
            @click="showDropdown = !showDropdown"
            class="flex items-center gap-2 p-1.5 hover:bg-white/50 rounded-xl transition-all"
          >
            <img
              src="https://ui-avatars.com/api/?name=Admin+User&background=6A5AF9&color=fff"
              alt="User"
              class="w-8 h-8 rounded-full ring-2 ring-white/60"
            />
            <svg class="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
            </svg>
          </button>

          <!-- Dropdown Menu (with glassmorphic effect) -->
          <div
            v-if="showDropdown"
            class="absolute right-0 mt-2 w-48 bg-white/90 backdrop-blur-md rounded-xl shadow-glass border border-white/40 py-2 overflow-hidden"
            style="backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);"
          >
            <a
              v-for="item in dropdownItems"
              :key="item.label"
              href="#"
              class="block px-4 py-2 text-sm text-gray-700 hover:bg-primary/10 hover:text-primary transition-all"
            >
              {{ item.label }}
            </a>
          </div>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { useTheme } from '../../composables/useTheme'

const { t, locale } = useI18n()
const { isDark, toggleTheme } = useTheme()

const searchQuery = ref('')
const showDropdown = ref(false)

const dropdownItems = computed(() => [
  { label: t('common.myProfile') },
  { label: t('common.accountSettings') },
  { label: t('common.helpCenter') },
  { label: t('common.logout') }
])

const greeting = computed(() => {
  const hour = new Date().getHours()
  if (hour < 12) return t('common.goodMorning')
  if (hour < 18) return t('common.goodAfternoon')
  return t('common.goodEvening')
})

const currentDate = computed(() => {
  const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' }
  const localeStr = locale.value === 'zh' ? 'zh-CN' : 'en-US'
  return new Date().toLocaleDateString(localeStr, options)
})

const toggleLanguage = () => {
  locale.value = locale.value === 'zh' ? 'en' : 'zh'
  localStorage.setItem('locale', locale.value)
}
</script>
