<template>
  <div class="min-h-screen bg-background-light relative overflow-hidden">
    <!-- Enhanced halo background system -->
    <div class="fixed inset-0 pointer-events-none overflow-hidden z-0">
      <!-- Top-right purple halo -->
      <div class="halo-bg halo-purple absolute -top-20 -right-20 w-[500px] h-[500px]"></div>

      <!-- Bottom-left blue halo -->
      <div class="halo-bg halo-blue absolute -bottom-32 -left-32 w-[600px] h-[600px]"></div>

      <!-- Center accent halo -->
      <div class="halo-bg absolute top-1/3 right-1/4 w-[400px] h-[400px]"
           style="background: radial-gradient(circle, rgba(192, 132, 252, 0.15) 0%, transparent 70%); filter: blur(120px);"></div>

      <!-- Flow light decoration on right edge -->
      <div class="flow-light absolute right-[15%] top-0 hidden xl:block"></div>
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
import Sidebar from '../components/layout/Sidebar.vue'
import Topbar from '../components/layout/Topbar.vue'
</script>
