<script setup lang="ts">
const route=useRoute()
</script>
<template><ProjectDetail :key="String(route.params.slug)" lang="ru" :slug="String(route.params.slug)"/></template>
