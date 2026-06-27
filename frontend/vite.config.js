import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src')
    }
  },
  server: {
    port: 3000,
    proxy: {
      // 代理后端 API 请求
      '/api': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      // 代理各模块 API
      '/booking': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/session': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/carpool': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/schedule': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/settlement': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/review': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/member': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/statistics': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/script': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/room': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/host': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/inventory': {
        target: 'http://localhost:5000',
        changeOrigin: true
      },
      '/auth': {
        target: 'http://localhost:5000',
        changeOrigin: true
      }
    }
  }
})
