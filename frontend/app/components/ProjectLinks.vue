<script setup lang="ts">
import type { Project } from '~/utils/apiTypes'
defineProps<{ project: Project; lang: string }>()
</script>
<template>
<div class="project-external-links" v-if="project.github_url || project.demo_url">
  <a v-if="project.github_url" class="project-link" :href="project.github_url" target="_blank" rel="noopener noreferrer">GitHub</a>
  <a v-if="project.demo_url" class="project-link" :href="project.demo_url" target="_blank" rel="noopener noreferrer">{{lang==='ru'?'Демонстрация':'Live demo'}}</a>
</div>
</template>
<style scoped>
.project-external-links { display:flex; gap:18px; flex-wrap:wrap; margin:18px 0 14px }
.project-link { font-size:.94rem; font-weight:600 }
.project-link::after { content:' →'; display:inline-block; margin-left:6px; transform:rotate(-45deg); color:var(--lime) }
.project-link:hover { color:var(--lime) }
</style>
