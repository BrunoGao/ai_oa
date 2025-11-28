<template>
  <header class="bg-white border-b border-gray-100 sticky top-0 z-10">
    <div class="px-8 py-4 flex items-center justify-between">
      <!-- Welcome Section -->
      <div>
        <h2 class="text-2xl font-bold text-gray-800">{{ greeting }}</h2>
        <p class="text-sm text-gray-500 mt-1">{{ currentDate }}</p>
      </div>

      <!-- Right Section -->
      <div class="flex items-center gap-4">
        <!-- Search Bar -->
        <div class="relative">
          <input
            type="text"
            placeholder="Search..."
            class="w-64 pl-10 pr-4 py-2 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary transition-all"
            v-model="searchQuery"
          />
          <svg
            class="w-5 h-5 text-gray-400 absolute left-3 top-1/2 -translate-y-1/2"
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

        <!-- Notification Icon -->
        <button class="relative p-2 text-gray-400 hover:text-gray-600 hover:bg-gray-50 rounded-lg transition-colors">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9"
            />
          </svg>
          <span class="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full"></span>
        </button>

        <!-- User Avatar with Dropdown -->
        <div class="relative">
          <button
            @click="showDropdown = !showDropdown"
            class="flex items-center gap-3 p-2 hover:bg-gray-50 rounded-xl transition-colors"
          >
            <img
              src="https://ui-avatars.com/api/?name=Admin+User&background=6366F1&color=fff"
              alt="User"
              class="w-9 h-9 rounded-full ring-2 ring-gray-100"
            />
            <svg class="w-4 h-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
            </svg>
          </button>

          <!-- Dropdown Menu -->
          <div
            v-if="showDropdown"
            class="absolute right-0 mt-2 w-48 bg-white rounded-xl shadow-card border border-gray-100 py-2"
          >
            <a
              v-for="item in dropdownItems"
              :key="item.label"
              href="#"
              class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-50 transition-colors"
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
