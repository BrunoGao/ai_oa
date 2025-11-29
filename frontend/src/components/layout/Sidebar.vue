<template>
  <aside class="w-64 h-screen fixed left-0 top-0 flex flex-col backdrop-blur-xl border-r shadow-glass z-30 transition-colors duration-300"
         :class="isDark ? 'bg-slate-900/40' : 'bg-white/60'"
         :style="isDark
           ? 'backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px); border-right: 1px solid rgba(139, 92, 246, 0.2); box-shadow: inset 2px 0 4px 0 rgba(139, 92, 246, 0.1), 4px 0 24px rgba(106, 90, 249, 0.15);'
           : 'backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px); border-right: 1px solid rgba(139, 92, 246, 0.15); box-shadow: inset 2px 0 4px 0 rgba(139, 92, 246, 0.05), 4px 0 24px rgba(0, 0, 0, 0.05);'">
    <!-- Logo Area -->
    <div class="p-6 border-b border-white/30">
      <div class="flex items-center gap-3">
        <div class="icon-container w-10 h-10 rounded-xl flex items-center justify-center relative overflow-hidden">
          <!-- Decorative glow point -->
          <div class="glow-point absolute -top-1 -right-1"></div>
          <div class="relative z-10 bg-gradient-to-br from-primary to-purple-600 w-9 h-9 rounded-lg flex items-center justify-center">
            <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
            </svg>
          </div>
        </div>
        <div>
          <h1 class="text-lg font-bold font-display transition-colors"
              :class="isDark ? 'text-white/90' : 'text-gray-800'">Teamify</h1>
          <p class="text-caption transition-colors"
             :class="isDark ? 'text-white/50' : 'text-gray-500'">Admin Dashboard</p>
        </div>
      </div>
    </div>

    <!-- Navigation Menu -->
    <nav class="flex-1 px-4 py-6 overflow-y-auto">
      <ul class="space-y-2">
        <li v-for="item in menuItems" :key="item.path">
          <router-link
            :to="item.path"
            class="flex items-center gap-3 px-4 py-2.5 rounded-xl transition-all duration-300 group relative overflow-hidden"
            :class="isActive(item.path)
              ? 'bg-gradient-to-r from-primary to-primary-600 text-white shadow-glow'
              : isDark ? 'text-white/60 hover:bg-white/10 hover:text-white/90' : 'text-gray-600 hover:bg-white/60 hover:shadow-soft'"
          >
            <!-- Glow effect on hover for non-active items -->
            <div v-if="!isActive(item.path)" class="absolute inset-0 bg-gradient-to-r from-primary/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>

            <svg class="w-5 h-5 relative z-10" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="item.icon" />
            </svg>
            <span class="font-medium text-sm relative z-10">{{ item.label }}</span>
          </router-link>
        </li>
      </ul>
    </nav>

    <!-- User Profile Section -->
    <div class="p-4 border-t border-white/30">
      <div class="flex items-center gap-3 px-3 py-2.5 rounded-xl hover:bg-white/60 cursor-pointer transition-all hover:shadow-soft">
        <img
          src="https://ui-avatars.com/api/?name=Admin+User&background=6A5AF9&color=fff"
          alt="User"
          class="w-9 h-9 rounded-full ring-2 ring-white/60"
        />
        <div class="flex-1 min-w-0">
          <p class="text-sm font-medium truncate transition-colors"
             :class="isDark ? 'text-white/80' : 'text-gray-800'">Admin User</p>
          <p class="text-caption transition-colors"
             :class="isDark ? 'text-white/50' : 'text-gray-500'">admin@teamify.com</p>
        </div>
      </div>
    </div>
  </aside>
</template>

<script setup>
import { useRoute } from 'vue-router'
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { useTheme } from '../../composables/useTheme'

const route = useRoute()
const { t } = useI18n()
const { isDark } = useTheme()

const menuItems = computed(() => [
  {
    path: '/dashboard',
    label: t('nav.dashboard'),
    icon: 'M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6'
  },
  {
    path: '/teams',
    label: t('nav.teams'),
    icon: 'M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z'
  },
  {
    path: '/employees',
    label: t('nav.employees'),
    icon: 'M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z'
  },
  {
    path: '/projects',
    label: t('nav.projects'),
    icon: 'M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z'
  },
  {
    path: '/settings',
    label: t('nav.settings'),
    icon: 'M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z M15 12a3 3 0 11-6 0 3 3 0 016 0z'
  }
])

const isActive = (path) => {
  return route.path === path
}
</script>
