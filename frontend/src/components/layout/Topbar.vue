<template>
  <header class="sticky top-0 z-20 backdrop-blur-xl bg-white/58 border-b border-white/30 shadow-sm" style="backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.5);">
    <div class="px-8 py-3 flex items-center justify-between">
      <!-- Welcome Section (more compact) -->
      <div>
        <h2 class="text-h2 text-gray-800">{{ greeting }}</h2>
        <p class="text-caption text-gray-500">{{ currentDate }}</p>
      </div>

      <!-- Right Section -->
      <div class="flex items-center gap-3">
        <!-- Search Bar (with glassmorphic effect) -->
        <div class="relative">
          <input
            type="text"
            placeholder="Search..."
            class="w-64 pl-10 pr-4 py-2 bg-white/50 backdrop-blur-sm border border-white/60 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/30 focus:border-primary focus:bg-white/70 transition-all placeholder:text-gray-400 text-sm"
            style="backdrop-filter: blur(4px); -webkit-backdrop-filter: blur(4px);"
            v-model="searchQuery"
          />
          <svg
            class="w-4 h-4 text-gray-400 absolute left-3 top-1/2 -translate-y-1/2"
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

        <!-- Notification Icon (with animated badge) -->
        <button class="relative p-2 text-gray-400 hover:text-primary hover:bg-white/50 rounded-lg transition-all">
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

const searchQuery = ref('')
const showDropdown = ref(false)

const dropdownItems = [
  { label: 'My Profile' },
  { label: 'Account Settings' },
  { label: 'Help Center' },
  { label: 'Logout' }
]

const greeting = computed(() => {
  const hour = new Date().getHours()
  if (hour < 12) return 'Good Morning! 👋'
  if (hour < 18) return 'Good Afternoon! 👋'
  return 'Good Evening! 👋'
})

const currentDate = computed(() => {
  const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' }
  return new Date().toLocaleDateString('en-US', options)
})
</script>
