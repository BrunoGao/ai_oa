<template>
  <div class="grid grid-cols-12 gap-4 h-[calc(100vh-120px)] max-h-[calc(100vh-120px)] overflow-hidden">
    <!-- 左侧 KPI 区域 (4列) -->
    <div class="col-span-4 grid grid-rows-4 gap-3 content-start">
      <div
        v-for="stat in stats"
        :key="stat.label"
        class="h-[140px] rounded-2xl cursor-pointer group transition-all duration-300 overflow-hidden relative"
        style="background: linear-gradient(135deg, rgba(255, 255, 255, 0.4) 0%, rgba(255, 255, 255, 0.1) 100%); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.2);"
      >
        <!-- Gradient top bar -->
        <div class="absolute top-0 left-0 w-full h-[2px] bg-gradient-to-r from-transparent via-purple-300/40 to-transparent"></div>

        <div class="p-4 h-full flex flex-col justify-between">
          <div class="flex items-start justify-between gap-3">
            <div class="flex-1 min-w-0">
              <p class="text-[10px] text-gray-500 font-semibold uppercase tracking-wider mb-1">{{ stat.label }}</p>
              <h3 class="mono-number text-3xl font-bold mt-0.5 mb-1.5"
                  style="background: linear-gradient(135deg, #1f2937 0%, #374151 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                {{ stat.value }}
              </h3>
            </div>
            <div class="icon-glow w-11 h-11 rounded-xl flex items-center justify-center flex-shrink-0">
              <div
                class="w-10 h-10 rounded-lg flex items-center justify-center transition-transform group-hover:scale-110"
                :style="{ background: `linear-gradient(135deg, ${stat.color}25, ${stat.color}10)` }"
              >
                <svg class="w-5 h-5" :style="{ color: stat.color, filter: `drop-shadow(0 2px 4px ${stat.color}40)` }" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" :d="stat.icon" />
                </svg>
              </div>
            </div>
          </div>
          <div class="flex items-center gap-1.5 text-[11px]" :class="stat.trend > 0 ? 'text-success' : 'text-red-500'">
            <svg class="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
              <path v-if="stat.trend > 0" d="M5.293 9.707a1 1 0 010-1.414l4-4a1 1 0 011.414 0l4 4a1 1 0 01-1.414 1.414L11 7.414V15a1 1 0 11-2 0V7.414L6.707 9.707a1 1 0 01-1.414 0z" />
              <path v-else d="M14.707 10.293a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 111.414-1.414L9 12.586V5a1 1 0 012 0v7.586l2.293-2.293a1 1 0 011.414 0z" />
            </svg>
            <span class="mono-number font-bold">{{ Math.abs(stat.trend) }}%</span>
            <span class="text-gray-400 text-[10px]">vs last month</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 右侧图表区域 (8列) -->
    <div class="col-span-8 grid gap-4" style="grid-template-rows: 280px 1fr;">
      <!-- 第一行: Bar Chart (Teams Strength) -->
      <div class="rounded-2xl p-4 overflow-hidden relative shadow-[0_4px_20px_rgba(0,0,0,0.05)]"
           style="background: linear-gradient(135deg, rgba(255, 255, 255, 0.4) 0%, rgba(255, 255, 255, 0.1) 100%); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.2);">
        <div class="absolute top-0 left-0 w-full h-[2px] bg-gradient-to-r from-transparent via-purple-300/40 to-transparent"></div>
        <div class="mb-3">
          <h3 class="text-lg font-semibold text-gray-800 font-display">Teams Strength</h3>
          <p class="text-xs text-gray-500 mt-0.5">Member distribution across teams</p>
        </div>
        <div class="h-[220px]">
          <TeamsBarChart height="220px" />
        </div>
      </div>

      <!-- 第二行: Donut Chart + Recent Activity -->
      <div class="grid grid-cols-2 gap-4 h-[260px]">
        <!-- Donut Chart -->
        <div class="rounded-2xl p-4 overflow-hidden relative shadow-[0_4px_20px_rgba(0,0,0,0.05)]"
             style="background: linear-gradient(135deg, rgba(255, 255, 255, 0.4) 0%, rgba(255, 255, 255, 0.1) 100%); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.2);">
          <div class="absolute top-0 left-0 w-full h-[2px] bg-gradient-to-r from-transparent via-purple-300/40 to-transparent"></div>
          <div class="mb-2">
            <h3 class="text-lg font-semibold text-gray-800 font-display">Employee Roles</h3>
            <p class="text-xs text-gray-500 mt-0.5">Distribution by role</p>
          </div>
          <div class="h-[190px]">
            <EmployeesCircleChart height="190px" />
          </div>
        </div>

        <!-- Recent Activity (横向3条记录) -->
        <div class="rounded-2xl p-4 overflow-hidden relative shadow-[0_4px_20px_rgba(0,0,0,0.05)] h-[260px]"
             style="background: linear-gradient(135deg, rgba(255, 255, 255, 0.4) 0%, rgba(255, 255, 255, 0.1) 100%); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.2);">
          <div class="absolute top-0 left-0 w-full h-[2px] bg-gradient-to-r from-transparent via-purple-300/40 to-transparent"></div>
          <div class="mb-2 flex items-center justify-between">
            <div>
              <h3 class="text-lg font-semibold text-gray-800 font-display">Recent Activity</h3>
              <p class="text-xs text-gray-500 mt-0.5">Latest updates</p>
            </div>
            <button class="text-primary text-xs font-medium hover:text-primary-700 transition-all px-2 py-1 rounded-lg hover:bg-primary/5">
              View All
            </button>
          </div>

          <!-- 横向排列3条记录 -->
          <div class="space-y-2.5 h-[190px] overflow-hidden">
            <div
              v-for="(notification, index) in notifications.slice(0, 3)"
              :key="notification.id"
              class="flex items-start gap-2.5 p-2.5 rounded-lg hover:bg-white/30 transition-all cursor-pointer border border-transparent hover:border-primary/15"
            >
              <div class="icon-glow w-9 h-9 rounded-lg flex items-center justify-center flex-shrink-0">
                <div
                  class="w-8 h-8 rounded-lg flex items-center justify-center"
                  :style="{ background: `linear-gradient(135deg, ${notification.color}25, ${notification.color}12)` }"
                >
                  <svg
                    class="w-4 h-4"
                    :style="{ color: notification.color, filter: `drop-shadow(0 1px 2px ${notification.color}40)` }"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" :d="notification.icon" />
                  </svg>
                </div>
              </div>
              <div class="flex-1 min-w-0">
                <p class="text-[12px] font-semibold text-gray-800 line-clamp-1">{{ notification.title }}</p>
                <p class="text-[10px] text-gray-500 mt-0.5 line-clamp-1">{{ notification.message }}</p>
                <p class="text-[9px] text-gray-400 mt-1 mono-number">{{ notification.time }}</p>
              </div>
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
    message: 'Mobile App Redesign project has been assigned',
    time: '5 min ago',
    color: '#6A5AF9',
    icon: 'M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z'
  },
  {
    id: 2,
    title: 'Team meeting scheduled',
    message: 'Frontend sync at 2:00 PM today',
    time: '1 hour ago',
    color: '#22C55E',
    icon: 'M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z'
  },
  {
    id: 3,
    title: 'Milestone completed',
    message: 'API Integration completed successfully',
    time: '1 day ago',
    color: '#A78BFA',
    icon: 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z'
  }
])
</script>

<style scoped>
/* 确保不出现滚动条 */
::-webkit-scrollbar {
  display: none;
}

/* Monospaced numbers */
.mono-number {
  font-family: 'JetBrains Mono', 'Menlo', monospace;
  font-feature-settings: "tnum";
}

/* Icon glow effect */
.icon-glow {
  position: relative;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.9) 0%, rgba(255, 255, 255, 0.6) 100%);
  box-shadow:
    0 2px 6px rgba(0, 0, 0, 0.04),
    inset 0 1px 2px rgba(255, 255, 255, 0.9),
    0 0 15px rgba(106, 90, 249, 0.12);
  backdrop-filter: blur(6px);
  -webkit-backdrop-filter: blur(6px);
  transition: all 0.3s ease;
}

.icon-glow:hover {
  box-shadow:
    0 3px 10px rgba(0, 0, 0, 0.06),
    inset 0 1px 2px rgba(255, 255, 255, 0.9),
    0 0 25px rgba(106, 90, 249, 0.25);
  transform: scale(1.05);
}
</style>
