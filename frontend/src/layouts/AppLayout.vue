<template>
  <div class="min-h-screen bg-[#F5F5FB]">
    <!-- Sidebar -->
    <Sidebar />

    <!-- Main Content Area -->
    <div class="pl-64">
      <!-- Top Bar -->
      <Topbar />

      <!-- Page Content -->
      <main class="p-8">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import Sidebar from '../components/layout/Sidebar.vue'
import Topbar from '../components/layout/Topbar.vue'
</script>
