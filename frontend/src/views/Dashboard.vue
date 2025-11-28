<template>
  <div class="space-y-6">
    <!-- Stats Cards Row -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-6">
      <div
        v-for="stat in stats"
        :key="stat.label"
        class="card hover:shadow-lg transition-shadow cursor-pointer"
      >
        <div class="flex items-start justify-between">
          <div>
            <p class="text-sm text-gray-500 font-medium">{{ stat.label }}</p>
            <h3 class="text-3xl font-bold text-gray-800 mt-2">{{ stat.value }}</h3>
            <p class="text-sm mt-2" :class="stat.trend > 0 ? 'text-green-600' : 'text-red-600'">
              <span>{{ stat.trend > 0 ? '↑' : '↓' }} {{ Math.abs(stat.trend) }}%</span>
              <span class="text-gray-400 ml-1">vs last month</span>
            </p>
          </div>
          <div
            class="w-12 h-12 rounded-xl flex items-center justify-center"
            :style="{ backgroundColor: stat.color + '20' }"
          >
            <svg class="w-6 h-6" :style="{ color: stat.color }" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="stat.icon" />
            </svg>
          </div>
        </div>
      </div>
    </div>

    <!-- Charts Row 1 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Teams Strength Chart -->
      <div class="card">
        <div class="mb-6">
          <h3 class="text-lg font-bold text-gray-800">Teams Strength</h3>
          <p class="text-sm text-gray-500 mt-1">Number of members per team</p>
        </div>
        <TeamsBarChart />
      </div>

      <!-- Employees Distribution -->
      <div class="card">
        <div class="mb-6">
          <h3 class="text-lg font-bold text-gray-800">Employees Distribution</h3>
          <p class="text-sm text-gray-500 mt-1">By role and department</p>
        </div>
        <EmployeesCircleChart />
      </div>
    </div>

    <!-- Charts Row 2 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Project Deliveries -->
      <div class="card">
        <div class="mb-6">
          <h3 class="text-lg font-bold text-gray-800">Project Deliveries</h3>
          <p class="text-sm text-gray-500 mt-1">Monthly project status trends</p>
        </div>
        <ProjectLineChart />
      </div>

      <!-- Notifications -->
      <div class="card">
        <div class="mb-6 flex items-center justify-between">
          <div>
            <h3 class="text-lg font-bold text-gray-800">Recent Notifications</h3>
            <p class="text-sm text-gray-500 mt-1">Latest updates and alerts</p>
          </div>
          <button class="text-primary text-sm font-medium hover:text-primary/80">View All</button>
        </div>
        <div class="space-y-4">
          <div
            v-for="notification in notifications"
            :key="notification.id"
            class="flex items-start gap-4 p-4 rounded-xl hover:bg-gray-50 transition-colors cursor-pointer"
          >
            <div
              class="w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0"
              :style="{ backgroundColor: notification.color + '20' }"
            >
              <svg
                class="w-5 h-5"
                :style="{ color: notification.color }"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="notification.icon" />
              </svg>
            </div>
            <div class="flex-1 min-w-0">
              <p class="text-sm font-medium text-gray-800">{{ notification.title }}</p>
              <p class="text-xs text-gray-500 mt-1">{{ notification.message }}</p>
              <p class="text-xs text-gray-400 mt-2">{{ notification.time }}</p>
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
    color: '#6366F1',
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
    color: '#8B5CF6',
    icon: 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z'
  }
])

const notifications = ref([
  {
    id: 1,
    title: 'New project assigned',
    message: 'You have been assigned to the Mobile App Redesign project',
    time: '5 minutes ago',
    color: '#6366F1',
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
    color: '#8B5CF6',
    icon: 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z'
  }
])
</script>
