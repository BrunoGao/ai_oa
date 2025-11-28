<template>
  <div class="space-y-6">
    <!-- Header -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-gray-800">Projects</h1>
        <p class="text-sm text-gray-500 mt-1">Track and manage all projects</p>
      </div>
      <button class="btn-primary">
        <span class="flex items-center gap-2">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          New Project
        </span>
      </button>
    </div>

    <!-- Filter Tabs -->
    <div class="card">
      <div class="flex items-center gap-4">
        <button
          v-for="tab in tabs"
          :key="tab"
          @click="activeTab = tab"
          class="px-6 py-2 rounded-xl font-medium transition-all"
          :class="activeTab === tab
            ? 'bg-primary text-white shadow-md'
            : 'text-gray-600 hover:bg-gray-100'"
        >
          {{ tab }}
        </button>
      </div>
    </div>

    <!-- Projects Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <div v-for="project in projects" :key="project.id" class="card hover:shadow-lg transition-shadow cursor-pointer">
        <!-- Project Header -->
        <div class="flex items-start justify-between mb-4">
          <div class="flex items-center gap-3">
            <div
              class="w-12 h-12 rounded-xl flex items-center justify-center text-white font-bold"
              :style="{ backgroundColor: project.color }"
            >
              {{ project.name.charAt(0) }}
            </div>
            <div>
              <h3 class="text-lg font-bold text-gray-800">{{ project.name }}</h3>
              <p class="text-sm text-gray-500">{{ project.client }}</p>
            </div>
          </div>
          <span
            class="inline-flex px-3 py-1 rounded-full text-xs font-medium"
            :class="getStatusClass(project.status)"
          >
            {{ project.status }}
          </span>
        </div>

        <!-- Project Description -->
        <p class="text-sm text-gray-600 mb-4">{{ project.description }}</p>

        <!-- Project Stats -->
        <div class="grid grid-cols-3 gap-4 mb-4 pb-4 border-b border-gray-100">
          <div>
            <p class="text-xs text-gray-500">Progress</p>
            <p class="text-lg font-bold text-gray-800 mt-1">{{ project.progress }}%</p>
          </div>
          <div>
            <p class="text-xs text-gray-500">Tasks</p>
            <p class="text-lg font-bold text-gray-800 mt-1">{{ project.completedTasks }}/{{ project.totalTasks }}</p>
          </div>
          <div>
            <p class="text-xs text-gray-500">Due Date</p>
            <p class="text-lg font-bold text-gray-800 mt-1">{{ project.dueDate }}</p>
          </div>
        </div>

        <!-- Progress Bar -->
        <div class="mb-4">
          <div class="flex items-center justify-between mb-2">
            <span class="text-xs text-gray-500">Completion</span>
            <span class="text-xs font-medium text-gray-700">{{ project.progress }}%</span>
          </div>
          <div class="w-full bg-gray-100 rounded-full h-2">
            <div
              class="h-2 rounded-full transition-all"
              :style="{ width: project.progress + '%', backgroundColor: project.color }"
            ></div>
          </div>
        </div>

        <!-- Team Members -->
        <div class="flex items-center justify-between">
          <div class="flex items-center -space-x-2">
            <img
              v-for="member in project.team.slice(0, 4)"
              :key="member"
              :src="member"
              class="w-8 h-8 rounded-full ring-2 ring-white"
            />
            <div
              v-if="project.team.length > 4"
              class="w-8 h-8 rounded-full bg-gray-200 ring-2 ring-white flex items-center justify-center text-xs font-medium text-gray-600"
            >
              +{{ project.team.length - 4 }}
            </div>
          </div>
          <button class="text-primary text-sm font-medium hover:text-primary/80">View Details →</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const activeTab = ref('All Projects')
const tabs = ['All Projects', 'Active', 'Completed', 'On Hold']

const getStatusClass = (status) => {
  const classes = {
    'In Progress': 'bg-blue-100 text-blue-700',
    'Completed': 'bg-green-100 text-green-700',
    'Planning': 'bg-purple-100 text-purple-700',
    'On Hold': 'bg-yellow-100 text-yellow-700'
  }
  return classes[status] || 'bg-gray-100 text-gray-700'
}

const projects = ref([
  {
    id: 1,
    name: 'Mobile App Redesign',
    client: 'TechCorp Inc.',
    description: 'Complete redesign of the mobile application with modern UI/UX principles',
    status: 'In Progress',
    progress: 65,
    completedTasks: 13,
    totalTasks: 20,
    dueDate: 'Dec 15',
    color: '#6366F1',
    team: [
      'https://ui-avatars.com/api/?name=User+1',
      'https://ui-avatars.com/api/?name=User+2',
      'https://ui-avatars.com/api/?name=User+3',
      'https://ui-avatars.com/api/?name=User+4'
    ]
  },
  {
    id: 2,
    name: 'E-commerce Platform',
    client: 'ShopNow LLC',
    description: 'Build a scalable e-commerce platform with payment integration',
    status: 'In Progress',
    progress: 42,
    completedTasks: 8,
    totalTasks: 19,
    dueDate: 'Jan 10',
    color: '#22C55E',
    team: [
      'https://ui-avatars.com/api/?name=User+5',
      'https://ui-avatars.com/api/?name=User+6',
      'https://ui-avatars.com/api/?name=User+7'
    ]
  },
  {
    id: 3,
    name: 'Dashboard Analytics',
    client: 'DataViz Co.',
    description: 'Create an advanced analytics dashboard with real-time data visualization',
    status: 'Planning',
    progress: 15,
    completedTasks: 3,
    totalTasks: 15,
    dueDate: 'Feb 5',
    color: '#F97316',
    team: [
      'https://ui-avatars.com/api/?name=User+8',
      'https://ui-avatars.com/api/?name=User+9',
      'https://ui-avatars.com/api/?name=User+10',
      'https://ui-avatars.com/api/?name=User+11',
      'https://ui-avatars.com/api/?name=User+12'
    ]
  },
  {
    id: 4,
    name: 'API Integration Suite',
    client: 'ConnectAPI',
    description: 'Integrate multiple third-party APIs and create unified documentation',
    status: 'Completed',
    progress: 100,
    completedTasks: 12,
    totalTasks: 12,
    dueDate: 'Nov 20',
    color: '#8B5CF6',
    team: [
      'https://ui-avatars.com/api/?name=User+13',
      'https://ui-avatars.com/api/?name=User+14'
    ]
  }
])
</script>
