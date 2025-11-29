<template>
  <div class="min-h-screen transition-colors duration-300 relative overflow-hidden"
       :class="isDark
         ? 'bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950'
         : 'bg-gradient-to-br from-slate-50 via-white to-slate-100'">
    <!-- Enhanced halo background system -->
    <div class="fixed inset-0 pointer-events-none overflow-hidden z-0">
      <template v-if="isDark">
        <!-- Dark theme halos -->
        <div class="halo-bg halo-purple absolute -top-20 -right-20 w-[500px] h-[500px]"></div>
        <div class="halo-bg halo-blue absolute -bottom-32 -left-32 w-[600px] h-[600px]"></div>
        <div class="halo-bg absolute top-1/3 right-1/4 w-[400px] h-[400px]"
             style="background: radial-gradient(circle, rgba(192, 132, 252, 0.15) 0%, transparent 70%); filter: blur(120px);"></div>
        <div class="flow-light absolute right-[15%] top-0 hidden xl:block"></div>
      </template>
      <template v-else>
        <!-- Light theme decorations -->
        <div class="absolute -top-20 -right-20 w-[500px] h-[500px]"
             style="background: radial-gradient(circle, rgba(139, 92, 246, 0.08) 0%, transparent 70%); filter: blur(100px);"></div>
        <div class="absolute -bottom-32 -left-32 w-[600px] h-[600px]"
             style="background: radial-gradient(circle, rgba(59, 130, 246, 0.06) 0%, transparent 70%); filter: blur(100px);"></div>
      </template>
    </div>

    <!-- Sidebar with enhanced glass -->
    <Sidebar />

    <!-- Main Content Area -->
    <div class="pl-64 relative z-10">
      <!-- Top Bar -->
      <Topbar />

      <!-- Page Content -->
      <main class="p-5 min-h-screen">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import { useTheme } from '../composables/useTheme'
import Sidebar from '../components/layout/Sidebar.vue'
import Topbar from '../components/layout/Topbar.vue'

const { isDark } = useTheme()
</script>
