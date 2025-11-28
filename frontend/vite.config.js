import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  server: {
    port: 6115,
    host: '0.0.0.0', // 允许远程访问
    strictPort: true, // 如果端口被占用则直接退出
  },
})
