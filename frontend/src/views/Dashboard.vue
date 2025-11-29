<template>
  <div class="relative min-h-[calc(100vh-100px)] overflow-hidden">
    <!-- Enhanced animated background particles -->
    <div class="absolute inset-0 overflow-hidden pointer-events-none">
      <div class="particle-field">
        <div v-for="i in 30" :key="i"
             class="particle"
             :style="{
               left: Math.random() * 100 + '%',
               top: Math.random() * 100 + '%',
               animationDelay: Math.random() * 5 + 's',
               animationDuration: (8 + Math.random() * 7) + 's'
             }"></div>
      </div>
    </div>

    <!-- Main content -->
    <div class="relative z-10 grid grid-cols-12 gap-4 h-full">
      <!-- LEFT COLUMN: AI Insights + Real-time Stats -->
      <div class="col-span-3 space-y-4">
        <!-- AI Insights Card -->
        <div class="ai-card group">
          <div class="flex items-center gap-2 mb-4">
            <div class="ai-icon-pulse">
              <svg class="w-5 h-5 text-purple-400" fill="currentColor" viewBox="0 0 20 20">
                <path d="M13 7H7v6h6V7z"/>
                <path fill-rule="evenodd" d="M7 2a1 1 0 012 0v1h2V2a1 1 0 112 0v1h2a2 2 0 012 2v2h1a1 1 0 110 2h-1v2h1a1 1 0 110 2h-1v2a2 2 0 01-2 2h-2v1a1 1 0 11-2 0v-1H9v1a1 1 0 11-2 0v-1H5a2 2 0 01-2-2v-2H2a1 1 0 110-2h1V9H2a1 1 0 010-2h1V5a2 2 0 012-2h2V2z"/>
              </svg>
            </div>
            <h3 class="text-sm font-bold text-white/90">AI Insights</h3>
            <span class="ml-auto px-2 py-0.5 bg-emerald-500/20 text-emerald-400 text-[10px] font-bold rounded-full pulse-glow">
              LIVE
            </span>
          </div>

          <div class="space-y-3">
            <div v-for="insight in aiInsights" :key="insight.id"
                 class="insight-item group/item">
              <div class="flex items-start gap-2">
                <div class="flex-shrink-0 w-6 h-6 rounded-lg flex items-center justify-center mt-0.5"
                     :class="insight.type === 'success' ? 'bg-emerald-500/20' :
                             insight.type === 'warning' ? 'bg-amber-500/20' : 'bg-blue-500/20'">
                  <svg class="w-3.5 h-3.5" :class="insight.type === 'success' ? 'text-emerald-400' :
                               insight.type === 'warning' ? 'text-amber-400' : 'text-blue-400'"
                       fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                          :d="insight.type === 'success' ? 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z' :
                              insight.type === 'warning' ? 'M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z' :
                              'M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z'" />
                  </svg>
                </div>
                <div class="flex-1">
                  <p class="text-xs text-white/70 leading-relaxed">{{ insight.text }}</p>
                  <span class="text-[10px] text-white/40 mt-1 block">{{ insight.time }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Real-time KPI Cards -->
        <div class="space-y-3">
          <div v-for="stat in stats" :key="stat.label" class="stat-card group">
            <div class="flex items-start justify-between mb-2">
              <div class="flex-1">
                <p class="text-[10px] text-white/50 font-bold uppercase tracking-wider mb-1">{{ stat.label }}</p>
                <div class="flex items-baseline gap-2">
                  <h3 class="stat-number-animated text-white font-mono"
                      :data-value="stat.value">
                    {{ animatedValues[stat.label] || stat.value }}
                  </h3>
                  <div class="flex items-center gap-1 text-[11px]"
                       :class="stat.trend > 0 ? 'text-emerald-400' : 'text-rose-400'">
                    <svg class="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
                      <path v-if="stat.trend > 0" d="M5.293 9.707a1 1 0 010-1.414l4-4a1 1 0 011.414 0l4 4a1 1 0 01-1.414 1.414L11 7.414V15a1 1 0 11-2 0V7.414L6.707 9.707a1 1 0 01-1.414 0z"/>
                      <path v-else d="M14.707 10.293a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 111.414-1.414L9 12.586V5a1 1 0 012 0v7.586l2.293-2.293a1 1 0 011.414 0z"/>
                    </svg>
                    <span class="font-bold">{{ Math.abs(stat.trend) }}%</span>
                  </div>
                </div>
              </div>
              <div class="metric-icon" :style="{ background: stat.gradient }">
                <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" :d="stat.icon"/>
                </svg>
              </div>
            </div>

            <!-- Mini sparkline -->
            <div class="h-8 flex items-end gap-0.5">
              <div v-for="(val, idx) in stat.sparkline" :key="idx"
                   class="flex-1 rounded-t transition-all duration-300 group-hover:opacity-100"
                   :class="val > 50 ? 'bg-emerald-500/30' : 'bg-blue-500/20'"
                   :style="{ height: val + '%' }"></div>
            </div>
          </div>
        </div>
      </div>

      <!-- CENTER COLUMN: Main Visualizations -->
      <div class="col-span-6 flex flex-col gap-4">
        <!-- Performance Overview -->
        <div class="main-chart-card flex-1">
          <div class="flex items-center justify-between mb-3">
            <div>
              <h3 class="text-lg font-bold text-white flex items-center gap-2">
                Performance Analytics
                <span class="text-xs text-emerald-400 font-normal flex items-center gap-1">
                  <span class="w-1.5 h-1.5 bg-emerald-400 rounded-full animate-pulse"></span>
                  Real-time
                </span>
              </h3>
              <p class="text-xs text-white/50 mt-0.5">Weekly task completion trends across all teams</p>
            </div>
            <div class="flex gap-2">
              <button v-for="period in ['7D', '30D', '90D']" :key="period"
                      @click="activePeriod = period"
                      class="px-3 py-1.5 text-xs font-bold rounded-lg transition-all"
                      :class="activePeriod === period
                        ? 'bg-gradient-to-r from-purple-500 to-pink-500 text-white shadow-lg'
                        : 'bg-white/5 text-white/60 hover:bg-white/10'">
                {{ period }}
              </button>
            </div>
          </div>
          <div class="flex-1" style="min-height: 280px;">
            <ProjectLineChart height="280px" />
          </div>
        </div>

        <!-- Team & Employee Grid -->
        <div class="grid grid-cols-2 gap-4" style="height: 340px;">
          <div class="chart-card-enhanced flex flex-col">
            <div class="flex items-center justify-between mb-3">
              <h3 class="text-sm font-bold text-white flex items-center gap-2">
                <span class="w-2 h-2 bg-gradient-to-r from-cyan-400 to-blue-500 rounded-full"></span>
                Team Distribution
              </h3>
              <span class="text-[10px] text-white/40 font-semibold">91 Total</span>
            </div>
            <div class="flex-1">
              <TeamsBarChart height="100%" />
            </div>
          </div>

          <div class="chart-card-enhanced flex flex-col">
            <div class="flex items-center justify-between mb-3">
              <h3 class="text-sm font-bold text-white flex items-center gap-2">
                <span class="w-2 h-2 bg-gradient-to-r from-purple-400 to-pink-500 rounded-full"></span>
                Role Distribution
              </h3>
              <span class="text-[10px] text-white/40 font-semibold">83 Members</span>
            </div>
            <div class="flex-1">
              <EmployeesCircleChart height="100%" />
            </div>
          </div>
        </div>
      </div>

      <!-- RIGHT COLUMN: Activity Stream + Quick Actions -->
      <div class="col-span-3 space-y-4">
        <!-- Quick Actions -->
        <div class="action-panel">
          <h3 class="text-xs font-bold text-white/80 mb-3 uppercase tracking-wider">Quick Actions</h3>
          <div class="grid grid-cols-2 gap-2">
            <button v-for="action in quickActions" :key="action.label"
                    @click="handleAction(action.label)"
                    class="quick-action-btn group">
              <div class="flex flex-col items-center gap-2 p-3">
                <div class="w-10 h-10 rounded-xl flex items-center justify-center transition-all group-hover:scale-110"
                     :style="{ background: action.gradient }">
                  <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="action.icon"/>
                  </svg>
                </div>
                <span class="text-[11px] font-semibold text-white/80">{{ action.label }}</span>
              </div>
            </button>
          </div>
        </div>

        <!-- Activity Stream -->
        <div class="activity-stream">
          <div class="flex items-center justify-between mb-3">
            <h3 class="text-xs font-bold text-white/80 uppercase tracking-wider">Activity Stream</h3>
            <button class="text-[10px] text-purple-400 hover:text-purple-300 font-semibold">
              View All →
            </button>
          </div>

          <div class="space-y-2 max-h-[600px] overflow-y-auto custom-scrollbar">
            <div v-for="activity in activities" :key="activity.id"
                 class="activity-item group/activity">
              <div class="flex gap-3">
                <div class="flex-shrink-0 relative">
                  <div class="w-8 h-8 rounded-lg flex items-center justify-center"
                       :style="{ background: activity.gradient }">
                    <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="activity.icon"/>
                    </svg>
                  </div>
                  <div class="absolute -bottom-0.5 -right-0.5 w-3 h-3 rounded-full border-2 border-slate-900"
                       :class="activity.status === 'online' ? 'bg-emerald-400' : 'bg-slate-600'"></div>
                </div>
                <div class="flex-1 min-w-0">
                  <p class="text-xs text-white/80 font-semibold line-clamp-1">{{ activity.title }}</p>
                  <p class="text-[11px] text-white/50 line-clamp-2 mt-0.5">{{ activity.description }}</p>
                  <div class="flex items-center gap-2 mt-1.5">
                    <span class="text-[10px] text-white/40">{{ activity.time }}</span>
                    <span v-if="activity.user" class="text-[10px] text-purple-400">by {{ activity.user }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- System Health -->
        <div class="health-panel">
          <h3 class="text-xs font-bold text-white/80 mb-3 uppercase tracking-wider">System Health</h3>
          <div class="space-y-2">
            <div v-for="metric in systemHealth" :key="metric.name"
                 class="flex items-center justify-between p-2 rounded-lg bg-white/5 hover:bg-white/10 transition-all">
              <span class="text-xs text-white/70">{{ metric.name }}</span>
              <div class="flex items-center gap-2">
                <div class="w-16 h-1.5 bg-white/10 rounded-full overflow-hidden">
                  <div class="h-full rounded-full transition-all duration-500"
                       :class="metric.value > 80 ? 'bg-emerald-400' : metric.value > 50 ? 'bg-amber-400' : 'bg-rose-400'"
                       :style="{ width: metric.value + '%' }"></div>
                </div>
                <span class="text-xs font-bold text-white/80 w-10 text-right">{{ metric.value }}%</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import TeamsBarChart from '../components/charts/TeamsBarChart.vue'
import EmployeesCircleChart from '../components/charts/EmployeesCircleChart.vue'
import ProjectLineChart from '../components/charts/ProjectLineChart.vue'

const activePeriod = ref('7D')
const animatedValues = ref({})

const aiInsights = ref([
  {
    id: 1,
    type: 'success',
    text: 'Project completion rate increased by 12% this week. Great momentum!',
    time: '2 min ago'
  },
  {
    id: 2,
    type: 'info',
    text: 'AI detected optimal time for team sync meetings: 2-3 PM daily',
    time: '15 min ago'
  },
  {
    id: 3,
    type: 'warning',
    text: 'Backend team workload is 23% above average. Consider rebalancing.',
    time: '1 hour ago'
  }
])

const stats = ref([
  {
    label: 'Active Projects',
    value: '48',
    trend: 12,
    icon: 'M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z',
    gradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    sparkline: [30, 45, 35, 50, 40, 60, 55, 70, 65, 80, 75, 85]
  },
  {
    label: 'Team Members',
    value: '73',
    trend: 8,
    icon: 'M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z',
    gradient: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
    sparkline: [40, 42, 45, 48, 50, 55, 58, 60, 62, 65, 68, 73]
  },
  {
    label: 'Completion',
    value: '94%',
    trend: 5,
    icon: 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z',
    gradient: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
    sparkline: [85, 86, 88, 89, 90, 91, 91, 92, 92, 93, 93, 94]
  },
  {
    label: 'Active Tasks',
    value: '127',
    trend: 15,
    icon: 'M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4',
    gradient: 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
    sparkline: [90, 95, 100, 105, 110, 115, 118, 120, 122, 124, 125, 127]
  }
])

const quickActions = ref([
  { label: 'New Project', icon: 'M12 4v16m8-8H4', gradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' },
  { label: 'Add Member', icon: 'M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z', gradient: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)' },
  { label: 'Reports', icon: 'M9 17v-2m3 2v-4m3 4v-6m2 10H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z', gradient: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)' },
  { label: 'Settings', icon: 'M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z', gradient: 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)' }
])

const activities = ref([
  { id: 1, title: 'Project "Mobile App" completed', description: 'All milestones achieved ahead of schedule', time: '5m ago', user: 'Sarah Chen', status: 'online', icon: 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z', gradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' },
  { id: 2, title: 'New team member joined', description: 'John Davis joined the DevOps team', time: '12m ago', user: 'System', status: 'online', icon: 'M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z', gradient: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)' },
  { id: 3, title: 'Code review completed', description: 'Backend API v2.1 approved and merged', time: '28m ago', user: 'Alex Kumar', status: 'online', icon: 'M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4', gradient: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)' },
  { id: 4, title: 'Sprint planning meeting', description: 'Q4 Sprint 3 goals defined', time: '1h ago', user: 'Maria Garcia', status: 'offline', icon: 'M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z', gradient: 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)' },
  { id: 5, title: 'Performance metrics updated', description: 'System response time improved by 15%', time: '2h ago', user: 'AI System', status: 'online', icon: 'M13 7h8m0 0v8m0-8l-8 8-4-4-6 6', gradient: 'linear-gradient(135deg, #30cfd0 0%, #330867 100%)' }
])

const systemHealth = ref([
  { name: 'CPU Usage', value: 65 },
  { name: 'Memory', value: 78 },
  { name: 'API Response', value: 92 },
  { name: 'Database', value: 88 }
])

// Animate numbers on mount
const animateValue = (label, start, end, duration) => {
  const startTime = Date.now()
  const animate = () => {
    const now = Date.now()
    const progress = Math.min((now - startTime) / duration, 1)
    const current = Math.floor(start + (end - start) * progress)
    animatedValues.value[label] = label.includes('%') ? current + '%' : current.toString()
    if (progress < 1) {
      requestAnimationFrame(animate)
    }
  }
  animate()
}

const handleAction = (label) => {
  console.log('Action clicked:', label)
}

onMounted(() => {
  // Animate stat values on load
  stats.value.forEach(stat => {
    const targetValue = parseInt(stat.value)
    animateValue(stat.label, 0, targetValue, 1500)
  })
})
</script>

<style scoped>
/* Particle animation background */
.particle-field {
  position: absolute;
  width: 100%;
  height: 100%;
}

.particle {
  position: absolute;
  width: 3px;
  height: 3px;
  background: radial-gradient(circle, rgba(167, 139, 250, 0.8) 0%, transparent 70%);
  border-radius: 50%;
  animation: float-particle linear infinite;
}

@keyframes float-particle {
  0% {
    transform: translateY(0) translateX(0);
    opacity: 0;
  }
  10% {
    opacity: 1;
  }
  90% {
    opacity: 1;
  }
  100% {
    transform: translateY(-100vh) translateX(50px);
    opacity: 0;
  }
}

/* AI Card */
.ai-card {
  background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(139, 92, 246, 0.05) 100%);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(139, 92, 246, 0.2);
  border-radius: 1rem;
  padding: 1rem;
  position: relative;
  overflow: hidden;
  transition: all 0.3s ease;
}

.ai-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 2px;
  background: linear-gradient(90deg, transparent, rgba(167, 139, 250, 0.6), transparent);
}

.ai-card:hover {
  border-color: rgba(167, 139, 250, 0.4);
  transform: translateY(-2px);
  box-shadow: 0 8px 32px rgba(139, 92, 246, 0.2);
}

.ai-icon-pulse {
  width: 32px;
  height: 32px;
  background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  animation: pulse-glow 2s ease-in-out infinite;
}

@keyframes pulse-glow {
  0%, 100% {
    box-shadow: 0 0 0 0 rgba(139, 92, 246, 0.7);
  }
  50% {
    box-shadow: 0 0 0 10px rgba(139, 92, 246, 0);
  }
}

.pulse-glow {
  animation: pulse-glow 2s ease-in-out infinite;
}

.insight-item {
  padding: 0.75rem;
  background: rgba(255, 255, 255, 0.03);
  border-radius: 0.5rem;
  border: 1px solid rgba(255, 255, 255, 0.05);
  transition: all 0.3s ease;
}

.insight-item:hover {
  background: rgba(255, 255, 255, 0.06);
  border-color: rgba(167, 139, 250, 0.3);
  transform: translateX(4px);
}

/* Stat Card */
.stat-card {
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.05) 0%, rgba(255, 255, 255, 0.02) 100%);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 1rem;
  padding: 1rem;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.stat-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
}

.stat-card:hover {
  border-color: rgba(255, 255, 255, 0.2);
  transform: translateY(-4px);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3);
}

.stat-number-animated {
  font-size: 2rem;
  font-weight: 700;
  background: linear-gradient(135deg, #fff 0%, rgba(255, 255, 255, 0.6) 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.metric-icon {
  width: 2.5rem;
  height: 2.5rem;
  border-radius: 0.75rem;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  transition: all 0.3s ease;
}

.stat-card:hover .metric-icon {
  transform: scale(1.1) rotate(5deg);
}

/* Main Chart Card */
.main-chart-card {
  background: linear-gradient(135deg, rgba(15, 23, 42, 0.6) 0%, rgba(30, 41, 59, 0.4) 100%);
  backdrop-filter: blur(24px);
  -webkit-backdrop-filter: blur(24px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 1.25rem;
  padding: 1.5rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
}

.chart-card-enhanced {
  background: linear-gradient(135deg, rgba(15, 23, 42, 0.5) 0%, rgba(30, 41, 59, 0.3) 100%);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 1rem;
  padding: 1rem;
  transition: all 0.3s ease;
}

.chart-card-enhanced:hover {
  border-color: rgba(255, 255, 255, 0.15);
  transform: translateY(-2px);
}

/* Action Panel */
.action-panel {
  background: linear-gradient(135deg, rgba(99, 102, 241, 0.08) 0%, rgba(139, 92, 246, 0.04) 100%);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(139, 92, 246, 0.15);
  border-radius: 1rem;
  padding: 1rem;
}

.quick-action-btn {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 0.75rem;
  transition: all 0.3s ease;
  cursor: pointer;
}

.quick-action-btn:hover {
  background: rgba(255, 255, 255, 0.06);
  border-color: rgba(255, 255, 255, 0.15);
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(139, 92, 246, 0.2);
}

/* Activity Stream */
.activity-stream {
  background: linear-gradient(135deg, rgba(15, 23, 42, 0.4) 0%, rgba(30, 41, 59, 0.3) 100%);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 1rem;
  padding: 1rem;
}

.activity-item {
  padding: 0.75rem;
  background: rgba(255, 255, 255, 0.02);
  border: 1px solid rgba(255, 255, 255, 0.05);
  border-radius: 0.75rem;
  transition: all 0.3s ease;
}

.activity-item:hover {
  background: rgba(255, 255, 255, 0.05);
  border-color: rgba(255, 255, 255, 0.1);
  transform: translateX(4px);
}

/* Health Panel */
.health-panel {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.05) 0%, rgba(5, 150, 105, 0.03) 100%);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(16, 185, 129, 0.15);
  border-radius: 1rem;
  padding: 1rem;
}

/* Custom Scrollbar */
.custom-scrollbar::-webkit-scrollbar {
  width: 4px;
}

.custom-scrollbar::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.05);
  border-radius: 2px;
}

.custom-scrollbar::-webkit-scrollbar-thumb {
  background: rgba(167, 139, 250, 0.4);
  border-radius: 2px;
}

.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background: rgba(167, 139, 250, 0.6);
}

/* Global dark theme */
:deep(.echarts-container) {
  background: transparent !important;
}
</style>
