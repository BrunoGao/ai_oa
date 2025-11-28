<template>
  <div class="space-y-6">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-800">Employees</h1>
        <p class="text-sm text-gray-500 mt-1">Manage your team members</p>
      </div>
      <button class="btn-primary">
        <span class="flex items-center gap-2">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          Add Employee
        </span>
      </button>
    </div>

    <!-- Search and Filter -->
    <div class="card">
      <div class="flex items-center gap-4">
        <div class="flex-1 relative">
          <input
            type="text"
            placeholder="Search employees..."
            v-model="searchQuery"
            class="w-full pl-10 pr-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
          />
          <svg
            class="w-5 h-5 text-gray-400 absolute left-3 top-1/2 -translate-y-1/2"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
          </svg>
        </div>
        <select class="px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary">
          <option>All Roles</option>
          <option>Engineer</option>
          <option>Designer</option>
          <option>Product Manager</option>
        </select>
        <select class="px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary">
          <option>All Teams</option>
          <option>Frontend</option>
          <option>Backend</option>
          <option>Design</option>
        </select>
      </div>
    </div>

    <!-- Employees Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="employee in employees" :key="employee.id" class="card hover:shadow-lg transition-shadow cursor-pointer">
        <div class="flex flex-col items-center text-center">
          <img :src="employee.avatar" class="w-20 h-20 rounded-full ring-4 ring-gray-100" />
          <h3 class="text-lg font-bold text-gray-800 mt-4">{{ employee.name }}</h3>
          <p class="text-sm text-gray-500 mt-1">{{ employee.role }}</p>
          <div class="flex items-center gap-2 mt-3">
            <span
              class="inline-flex px-3 py-1 rounded-full text-xs font-medium"
              :style="{ backgroundColor: employee.teamColor + '20', color: employee.teamColor }"
            >
              {{ employee.team }}
            </span>
          </div>

          <div class="w-full border-t border-gray-100 mt-6 pt-6">
            <div class="grid grid-cols-3 gap-4">
              <div>
                <p class="text-2xl font-bold text-gray-800">{{ employee.projects }}</p>
                <p class="text-xs text-gray-500 mt-1">Projects</p>
              </div>
              <div>
                <p class="text-2xl font-bold text-gray-800">{{ employee.tasks }}</p>
                <p class="text-xs text-gray-500 mt-1">Tasks</p>
              </div>
              <div>
                <p class="text-2xl font-bold text-gray-800">{{ employee.rating }}</p>
                <p class="text-xs text-gray-500 mt-1">Rating</p>
              </div>
            </div>
          </div>

          <div class="w-full flex items-center gap-2 mt-6">
            <button class="flex-1 btn-secondary text-sm">
              <svg class="w-4 h-4 inline mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
              </svg>
              Email
            </button>
            <button class="flex-1 btn-primary text-sm">
              <svg class="w-4 h-4 inline mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
              </svg>
              Profile
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const searchQuery = ref('')

const employees = ref([
  {
    id: 1,
    name: 'Alex Morgan',
    role: 'Senior Frontend Engineer',
    team: 'Frontend',
    teamColor: '#6366F1',
    avatar: 'https://ui-avatars.com/api/?name=Alex+Morgan&background=6366F1&color=fff',
    projects: 8,
    tasks: 24,
    rating: 4.8
  },
  {
    id: 2,
    name: 'Jessica Parker',
    role: 'UI/UX Designer',
    team: 'Design',
    teamColor: '#8B5CF6',
    avatar: 'https://ui-avatars.com/api/?name=Jessica+Parker&background=8B5CF6&color=fff',
    projects: 6,
    tasks: 18,
    rating: 4.9
  },
  {
    id: 3,
    name: 'Michael Chen',
    role: 'Backend Engineer',
    team: 'Backend',
    teamColor: '#22C55E',
    avatar: 'https://ui-avatars.com/api/?name=Michael+Chen&background=22C55E&color=fff',
    projects: 10,
    tasks: 32,
    rating: 4.7
  },
  {
    id: 4,
    name: 'Sarah Williams',
    role: 'Product Manager',
    team: 'Product',
    teamColor: '#F97316',
    avatar: 'https://ui-avatars.com/api/?name=Sarah+Williams&background=F97316&color=fff',
    projects: 12,
    tasks: 28,
    rating: 4.6
  },
  {
    id: 5,
    name: 'David Lee',
    role: 'DevOps Engineer',
    team: 'DevOps',
    teamColor: '#EC4899',
    avatar: 'https://ui-avatars.com/api/?name=David+Lee&background=EC4899&color=fff',
    projects: 5,
    tasks: 15,
    rating: 4.8
  },
  {
    id: 6,
    name: 'Emma Thompson',
    role: 'QA Engineer',
    team: 'QA',
    teamColor: '#14B8A6',
    avatar: 'https://ui-avatars.com/api/?name=Emma+Thompson&background=14B8A6&color=fff',
    projects: 7,
    tasks: 22,
    rating: 4.7
  }
])
</script>
