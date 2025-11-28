<template>
  <div class="space-y-6">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-800">Teams</h1>
        <p class="text-sm text-gray-500 mt-1">Manage your organization teams</p>
      </div>
      <button class="btn-primary">
        <span class="flex items-center gap-2">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          Add Team
        </span>
      </button>
    </div>

    <!-- Search and Filter -->
    <div class="card">
      <div class="flex items-center gap-4">
        <div class="flex-1 relative">
          <input
            type="text"
            placeholder="Search teams..."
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
          <option>All Departments</option>
          <option>Engineering</option>
          <option>Design</option>
          <option>Product</option>
        </select>
      </div>
    </div>

    <!-- Teams Table -->
    <div class="card overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead>
            <tr class="border-b border-gray-100">
              <th class="text-left py-4 px-6 text-sm font-semibold text-gray-700">Team Name</th>
              <th class="text-left py-4 px-6 text-sm font-semibold text-gray-700">Lead</th>
              <th class="text-left py-4 px-6 text-sm font-semibold text-gray-700">Members</th>
              <th class="text-left py-4 px-6 text-sm font-semibold text-gray-700">Projects</th>
              <th class="text-left py-4 px-6 text-sm font-semibold text-gray-700">Status</th>
              <th class="text-left py-4 px-6 text-sm font-semibold text-gray-700">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="team in teams" :key="team.id" class="border-b border-gray-50 hover:bg-gray-50 transition-colors">
              <td class="py-4 px-6">
                <div class="flex items-center gap-3">
                  <div
                    class="w-10 h-10 rounded-lg flex items-center justify-center text-white font-bold"
                    :style="{ backgroundColor: team.color }"
                  >
                    {{ team.name.charAt(0) }}
                  </div>
                  <div>
                    <p class="font-medium text-gray-800">{{ team.name }}</p>
                    <p class="text-xs text-gray-500">{{ team.department }}</p>
                  </div>
                </div>
              </td>
              <td class="py-4 px-6">
                <div class="flex items-center gap-2">
                  <img :src="team.lead.avatar" class="w-8 h-8 rounded-full" />
                  <span class="text-sm text-gray-700">{{ team.lead.name }}</span>
                </div>
              </td>
              <td class="py-4 px-6">
                <span class="text-sm text-gray-700">{{ team.members }} members</span>
              </td>
              <td class="py-4 px-6">
                <span class="text-sm text-gray-700">{{ team.projects }} active</span>
              </td>
              <td class="py-4 px-6">
                <span
                  class="inline-flex px-3 py-1 rounded-full text-xs font-medium"
                  :class="team.status === 'Active' ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'"
                >
                  {{ team.status }}
                </span>
              </td>
              <td class="py-4 px-6">
                <div class="flex items-center gap-2">
                  <button class="p-2 hover:bg-gray-100 rounded-lg transition-colors">
                    <svg class="w-4 h-4 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
                    </svg>
                  </button>
                  <button class="p-2 hover:bg-gray-100 rounded-lg transition-colors">
                    <svg class="w-4 h-4 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                    </svg>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const searchQuery = ref('')

const teams = ref([
  {
    id: 1,
    name: 'Frontend Team',
    department: 'Engineering',
    lead: { name: 'John Smith', avatar: 'https://ui-avatars.com/api/?name=John+Smith' },
    members: 12,
    projects: 5,
    status: 'Active',
    color: '#6366F1'
  },
  {
    id: 2,
    name: 'Backend Team',
    department: 'Engineering',
    lead: { name: 'Sarah Johnson', avatar: 'https://ui-avatars.com/api/?name=Sarah+Johnson' },
    members: 15,
    projects: 8,
    status: 'Active',
    color: '#22C55E'
  },
  {
    id: 3,
    name: 'DevOps Team',
    department: 'Operations',
    lead: { name: 'Mike Wilson', avatar: 'https://ui-avatars.com/api/?name=Mike+Wilson' },
    members: 8,
    projects: 3,
    status: 'Active',
    color: '#F97316'
  },
  {
    id: 4,
    name: 'Design Team',
    department: 'Design',
    lead: { name: 'Emily Davis', avatar: 'https://ui-avatars.com/api/?name=Emily+Davis' },
    members: 6,
    projects: 4,
    status: 'Active',
    color: '#8B5CF6'
  },
  {
    id: 5,
    name: 'QA Team',
    department: 'Quality Assurance',
    lead: { name: 'David Brown', avatar: 'https://ui-avatars.com/api/?name=David+Brown' },
    members: 10,
    projects: 6,
    status: 'Active',
    color: '#EC4899'
  }
])
</script>
