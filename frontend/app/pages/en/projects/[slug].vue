<script setup lang="ts">
const route=useRoute()
</script>
<template><ProjectDetail :key="String(route.params.slug)" lang="en" :slug="String(route.params.slug)"/></template>
