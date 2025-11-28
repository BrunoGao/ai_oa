<template>
  <div class="space-y-5">
    <!-- Stats Cards Row (More compact height, glassmorphic) -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div
        v-for="stat in stats"
        :key="stat.label"
        class="card-glass cursor-pointer group"
      >
        <div class="flex items-start justify-between">
          <div class="flex-1">
            <p class="text-caption text-gray-500 font-medium uppercase tracking-wide">{{ stat.label }}</p>
            <h3 class="stat-number text-gray-800 mt-1.5">{{ stat.value }}</h3>
            <p class="text-xs mt-2 flex items-center gap-1" :class="stat.trend > 0 ? 'text-success' : 'text-red-500'">
              <svg class="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
                <path v-if="stat.trend > 0" d="M5.293 9.707a1 1 0 010-1.414l4-4a1 1 0 011.414 0l4 4a1 1 0 01-1.414 1.414L11 7.414V15a1 1 0 11-2 0V7.414L6.707 9.707a1 1 0 01-1.414 0z" />
                <path v-else d="M14.707 10.293a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 111.414-1.414L9 12.586V5a1 1 0 012 0v7.586l2.293-2.293a1 1 0 011.414 0z" />
              </svg>
              <span class="font-semibold">{{ Math.abs(stat.trend) }}%</span>
              <span class="text-gray-400">vs last month</span>
            </p>
          </div>
          <div class="icon-container w-11 h-11 rounded-xl flex items-center justify-center relative">
            <div
              class="w-10 h-10 rounded-lg flex items-center justify-center transition-transform group-hover:scale-110"
              :style="{ background: `linear-gradient(135deg, ${stat.color}15, ${stat.color}08)` }"
            >
              <svg class="w-5 h-5" :style="{ color: stat.color }" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="stat.icon" />
              </svg>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Charts Row 1 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
      <!-- Teams Strength Chart -->
      <div class="chart-card">
        <div class="mb-5 relative z-10">
          <h3 class="text-h2 text-gray-800 font-display">Teams Strength</h3>
          <p class="text-subtitle mt-0.5">Number of members per team</p>
        </div>
        <div class="relative z-10">
          <TeamsBarChart />
        </div>
      </div>

      <!-- Employees Distribution -->
      <div class="chart-card">
        <div class="mb-5 relative z-10">
          <h3 class="text-h2 text-gray-800 font-display">Employees Distribution</h3>
          <p class="text-subtitle mt-0.5">By role and department</p>
        </div>
        <div class="relative z-10">
          <EmployeesCircleChart />
        </div>
      </div>
    </div>

    <!-- Charts Row 2 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
      <!-- Project Deliveries -->
      <div class="chart-card">
        <div class="mb-5 relative z-10">
          <h3 class="text-h2 text-gray-800 font-display">Project Deliveries</h3>
          <p class="text-subtitle mt-0.5">Monthly project status trends</p>
        </div>
        <div class="relative z-10">
          <ProjectLineChart />
        </div>
      </div>

      <!-- Notifications -->
      <div class="card">
        <div class="mb-4 flex items-center justify-between">
          <div>
            <h3 class="text-h2 text-gray-800 font-display">Recent Notifications</h3>
            <p class="text-subtitle mt-0.5">Latest updates and alerts</p>
          </div>
          <button class="text-primary text-sm font-medium hover:text-primary-600 transition-colors hover:shadow-glow px-3 py-1.5 rounded-lg hover:bg-primary/5">
            View All
          </button>
        </div>
        <div class="space-y-2 max-h-[320px] overflow-y-auto">
          <div
            v-for="notification in notifications"
            :key="notification.id"
            class="flex items-start gap-3 p-3 rounded-xl hover:bg-white/60 transition-all cursor-pointer border border-transparent hover:border-primary/10"
          >
            <div
              class="icon-container w-9 h-9 rounded-lg flex items-center justify-center flex-shrink-0"
            >
              <div
                class="w-8 h-8 rounded-lg flex items-center justify-center"
                :style="{ background: `linear-gradient(135deg, ${notification.color}15, ${notification.color}08)` }"
              >
                <svg
                  class="w-4 h-4"
                  :style="{ color: notification.color }"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="notification.icon" />
                </svg>
              </div>
            </div>
            <div class="flex-1 min-w-0">
              <p class="text-sm font-medium text-gray-800">{{ notification.title }}</p>
              <p class="text-caption text-gray-500 mt-0.5 line-clamp-1">{{ notification.message }}</p>
              <p class="text-caption text-gray-400 mt-1">{{ notification.time }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import TeamsBarChart from '../components/charts/TeamsBarChart.vue'
import EmployeesCircleChart from '../components/charts/EmployeesCircleChart.vue'
import ProjectLineChart from '../components/charts/ProjectLineChart.vue'

const stats = ref([
  {
    label: 'Total Projects',
    value: '48',
    trend: 12,
    color: '#6A5AF9',
    icon: 'M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z'
  },
  {
    label: 'Total Employees',
    value: '73',
    trend: 8,
    color: '#22C55E',
    icon: 'M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z'
  },
  {
    label: 'Active Teams',
    value: '12',
    trend: 5,
    color: '#F97316',
    icon: 'M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z'
  },
  {
    label: 'Completion Rate',
    value: '94%',
    trend: 3,
    color: '#A78BFA',
    icon: 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z'
  }
])

const notifications = ref([
  {
    id: 1,
    title: 'New project assigned',
    message: 'You have been assigned to the Mobile App Redesign project',
    time: '5 minutes ago',
    color: '#6A5AF9',
    icon: 'M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z'
  },
  {
    id: 2,
    title: 'Team meeting scheduled',
    message: 'Frontend team sync meeting at 2:00 PM today',
    time: '1 hour ago',
    color: '#22C55E',
    icon: 'M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z'
  },
  {
    id: 3,
    title: 'New employee joined',
    message: 'Sarah Johnson joined the Design team',
    time: '3 hours ago',
    color: '#F97316',
    icon: 'M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z'
  },
  {
    id: 4,
    title: 'Project milestone completed',
    message: 'API Integration milestone completed successfully',
    time: '1 day ago',
    color: '#A78BFA',
    icon: 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z'
  }
])
</script>
