<template>
  <div class="default-layout">
    <slot></slot>
  </div>
</template>

<script setup>
// 默认布局组件 - 配合 App.vue 使用
// 可根据需要扩展更多布局模式
</script>

<style scoped>
.default-layout {
  width: 100%;
  height: 100%;
}
</style>
