# 国际化和主题切换功能指南

## 🌍 功能概述

本项目现已支持:
- ✅ **中英文切换** (Chinese/English)
- ✅ **亮色/暗色主题切换** (Light/Dark Theme)
- ✅ **自动保存用户偏好设置**

## 🎯 使用方法

### 1. 语言切换

在顶部导航栏右侧找到语言切换按钮:
- **中** - 切换到中文
- **EN** - 切换到英文

**自动检测**: 首次访问时会根据浏览器语言自动选择语言

### 2. 主题切换

在顶部导航栏右侧找到主题切换按钮:
- **☀️ 太阳图标** - 点击切换到亮色主题
- **🌙 月亮图标** - 点击切换到暗色主题

**默认设置**: 首次访问时默认为暗色主题

## 📁 项目结构

```
frontend/
├── src/
│   ├── locales/              # 国际化文件
│   │   ├── index.js          # i18n 配置
│   │   ├── en.js             # 英文翻译
│   │   └── zh.js             # 中文翻译
│   ├── composables/          # Vue Composables
│   │   └── useTheme.js       # 主题管理
│   ├── components/
│   │   └── layout/
│   │       ├── Topbar.vue    # 顶部导航 (含切换按钮)
│   │       └── Sidebar.vue   # 侧边栏
│   ├── layouts/
│   │   └── AppLayout.vue     # 主布局 (主题样式)
│   └── main.js               # i18n 集成
```

## 🔧 开发指南

### 添加新的翻译文本

#### 1. 在语言文件中添加翻译

**src/locales/en.js**:
```javascript
export default {
  common: {
    newKey: 'New Text',
    // ...
  }
}
```

**src/locales/zh.js**:
```javascript
export default {
  common: {
    newKey: '新文本',
    // ...
  }
}
```

#### 2. 在组件中使用

```vue
<template>
  <div>{{ $t('common.newKey') }}</div>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// 在 JavaScript 中使用
console.log(t('common.newKey'))
</script>
```

### 在新组件中集成主题

#### 1. 导入 useTheme composable

```vue
<script setup>
import { useTheme } from '@/composables/useTheme'

const { isDark, toggleTheme } = useTheme()
</script>
```

#### 2. 使用动态类名

```vue
<template>
  <div
    :class="isDark
      ? 'bg-slate-900 text-white'
      : 'bg-white text-gray-800'"
  >
    内容
  </div>
</template>
```

### 主题样式规范

#### 暗色主题 (Dark Theme)
```css
/* 背景 */
bg-slate-900/40        /* 主要背景 */
bg-slate-800/50        /* 次要背景 */
bg-white/5             /* 卡片背景 */

/* 文字 */
text-white/90          /* 主要文字 */
text-white/60          /* 次要文字 */
text-white/40          /* 占位符/禁用 */

/* 边框 */
border-purple-500/20   /* 主要边框 */
border-white/10        /* 次要边框 */
```

#### 亮色主题 (Light Theme)
```css
/* 背景 */
bg-white/60            /* 主要背景 */
bg-white/50            /* 次要背景 */
bg-gray-100            /* 卡片背景 */

/* 文字 */
text-gray-800          /* 主要文字 */
text-gray-600          /* 次要文字 */
text-gray-400          /* 占位符/禁用 */

/* 边框 */
border-purple-500/15   /* 主要边框 */
border-gray-200        /* 次要边框 */
```

## 🎨 主题切换原理

### 1. 状态管理

```javascript
// composables/useTheme.js
const isDark = ref(savedTheme === 'dark')

watch(isDark, (newValue) => {
  const theme = newValue ? 'dark' : 'light'
  localStorage.setItem(THEME_KEY, theme)

  if (newValue) {
    document.documentElement.classList.add('dark')
  } else {
    document.documentElement.classList.remove('dark')
  }
})
```

### 2. 持久化存储

- 主题偏好存储在 `localStorage` 的 `app-theme` 键
- 语言偏好存储在 `localStorage` 的 `locale` 键
- 页面刷新后自动恢复用户设置

## 📝 已国际化的组件

✅ **Topbar.vue**
- 问候语 (早上好/下午好/晚上好)
- 搜索框占位符
- 日期显示格式
- 下拉菜单项

✅ **Sidebar.vue**
- 导航菜单项
  - Dashboard / 仪表盘
  - Teams / 团队
  - Employees / 员工
  - Projects / 项目
  - Settings / 设置

✅ **Dashboard.vue** (待完成)
- AI Insights
- 性能分析
- 团队分布
- 角色分布
- 快速操作
- 活动流
- 系统健康

## 🚀 未来扩展

### 支持更多语言

在 `src/locales/` 下添加新语言文件:

```javascript
// src/locales/ja.js (日语)
export default {
  common: {
    welcome: 'ようこそ',
    // ...
  }
}

// src/locales/index.js
import ja from './ja'

messages: {
  en,
  zh,
  ja  // 添加新语言
}
```

### 添加更多主题

扩展 `useTheme.js` 支持自定义主题:

```javascript
const themes = ['light', 'dark', 'auto', 'custom']
const currentTheme = ref('dark')
```

## 📚 相关文档

- [Vue I18n 官方文档](https://vue-i18n.intlify.dev/)
- [Tailwind CSS Dark Mode](https://tailwindcss.com/docs/dark-mode)
- [Vue Composables](https://vuejs.org/guide/reusability/composables.html)

---

**生成时间**: 2025-11-29
**版本**: 1.0.0
**框架**: Vue 3 + Vue I18n + Tailwind CSS
