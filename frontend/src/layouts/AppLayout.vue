<template>
  <div class="min-h-screen bg-background-light relative overflow-hidden">
    <!-- Decorative background gradients for depth -->
    <div class="fixed inset-0 pointer-events-none overflow-hidden">
      <!-- Top-left accent -->
      <div class="absolute -top-40 -left-40 w-96 h-96 bg-primary/5 rounded-full blur-3xl"></div>
      <!-- Bottom-right accent -->
      <div class="absolute -bottom-40 -right-40 w-96 h-96 bg-purple-500/5 rounded-full blur-3xl"></div>
    </div>

    <!-- Sidebar -->
    <Sidebar />

    <!-- Main Content Area -->
    <div class="pl-64 relative z-10">
      <!-- Top Bar -->
      <Topbar />

      <!-- Page Content with subtle layered background -->
      <main class="p-6 min-h-screen">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import Sidebar from '../components/layout/Sidebar.vue'
import Topbar from '../components/layout/Topbar.vue'
</script>
