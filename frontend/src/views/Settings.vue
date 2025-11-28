<template>
  <div class="space-y-6">
    <!-- Header -->
    <div>
      <h1 class="text-2xl font-bold text-gray-800">Settings</h1>
      <p class="text-sm text-gray-500 mt-1">Manage your account and application preferences</p>
    </div>

    <!-- Settings Tabs -->
    <div class="card">
      <div class="flex gap-2 border-b border-gray-100 pb-4">
        <button
          v-for="tab in tabs"
          :key="tab"
          @click="activeTab = tab"
          class="px-4 py-2 rounded-lg font-medium transition-all text-sm"
          :class="activeTab === tab
            ? 'bg-primary text-white'
            : 'text-gray-600 hover:bg-gray-100'"
        >
          {{ tab }}
        </button>
      </div>

      <!-- Profile Settings -->
      <div v-if="activeTab === 'Profile'" class="pt-6 space-y-6">
        <div class="flex items-center gap-6">
          <img
            src="https://ui-avatars.com/api/?name=Admin+User&background=6366F1&color=fff&size=128"
            class="w-24 h-24 rounded-full ring-4 ring-gray-100"
          />
          <div>
            <button class="btn-primary text-sm">Change Avatar</button>
            <p class="text-xs text-gray-500 mt-2">JPG, PNG or GIF. Max size 2MB</p>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Full Name</label>
            <input
              type="text"
              value="Admin User"
              class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
            />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Email Address</label>
            <input
              type="email"
              value="admin@teamify.com"
              class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
            />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Phone Number</label>
            <input
              type="tel"
              value="+1 (555) 123-4567"
              class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
            />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Job Title</label>
            <input
              type="text"
              value="System Administrator"
              class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
            />
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Bio</label>
          <textarea
            rows="4"
            class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
            placeholder="Tell us about yourself..."
          ></textarea>
        </div>

        <div class="flex justify-end gap-3">
          <button class="btn-secondary">Cancel</button>
          <button class="btn-primary">Save Changes</button>
        </div>
      </div>

      <!-- Account Settings -->
      <div v-if="activeTab === 'Account'" class="pt-6 space-y-6">
        <div>
          <h3 class="text-lg font-bold text-gray-800 mb-4">Change Password</h3>
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Current Password</label>
              <input
                type="password"
                class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">New Password</label>
              <input
                type="password"
                class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Confirm New Password</label>
              <input
                type="password"
                class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary"
              />
            </div>
          </div>
          <button class="btn-primary mt-4">Update Password</button>
        </div>

        <div class="border-t border-gray-100 pt-6">
          <h3 class="text-lg font-bold text-gray-800 mb-4">Two-Factor Authentication</h3>
          <div class="flex items-center justify-between p-4 bg-gray-50 rounded-xl">
            <div>
              <p class="font-medium text-gray-800">Enable 2FA</p>
              <p class="text-sm text-gray-500">Add an extra layer of security to your account</p>
            </div>
            <label class="relative inline-flex items-center cursor-pointer">
              <input type="checkbox" class="sr-only peer" />
              <div class="w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-primary/20 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary"></div>
            </label>
          </div>
        </div>
      </div>

      <!-- Notifications Settings -->
      <div v-if="activeTab === 'Notifications'" class="pt-6 space-y-4">
        <div
          v-for="notification in notificationSettings"
          :key="notification.id"
          class="flex items-center justify-between p-4 hover:bg-gray-50 rounded-xl transition-colors"
        >
          <div>
            <p class="font-medium text-gray-800">{{ notification.title }}</p>
            <p class="text-sm text-gray-500">{{ notification.description }}</p>
          </div>
          <label class="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" :checked="notification.enabled" class="sr-only peer" />
            <div class="w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-primary/20 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary"></div>
          </label>
        </div>
      </div>

      <!-- Preferences -->
      <div v-if="activeTab === 'Preferences'" class="pt-6 space-y-6">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Language</label>
          <select class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary">
            <option>English (US)</option>
            <option>Spanish</option>
            <option>French</option>
            <option>German</option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Timezone</label>
          <select class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary">
            <option>UTC-8 (Pacific Time)</option>
            <option>UTC-5 (Eastern Time)</option>
            <option>UTC+0 (GMT)</option>
            <option>UTC+1 (CET)</option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Date Format</label>
          <select class="w-full px-4 py-2 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/20 focus:border-primary">
            <option>MM/DD/YYYY</option>
            <option>DD/MM/YYYY</option>
            <option>YYYY-MM-DD</option>
          </select>
        </div>
        <button class="btn-primary">Save Preferences</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const activeTab = ref('Profile')
const tabs = ['Profile', 'Account', 'Notifications', 'Preferences']

const notificationSettings = ref([
  {
    id: 1,
    title: 'Email Notifications',
    description: 'Receive email updates about your projects',
    enabled: true
  },
  {
    id: 2,
    title: 'Push Notifications',
    description: 'Get push notifications on your device',
    enabled: true
  },
  {
    id: 3,
    title: 'Task Reminders',
    description: 'Receive reminders about upcoming tasks',
    enabled: false
  },
  {
    id: 4,
    title: 'Weekly Reports',
    description: 'Get weekly summary reports via email',
    enabled: true
  },
  {
    id: 5,
    title: 'Team Updates',
    description: 'Notifications about team activity',
    enabled: false
  }
])
</script>
