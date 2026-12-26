<script setup lang="ts">
import type { NuxtError } from '#app'
const props = defineProps<{error: NuxtError}>()
const isNotFound = computed(()=>props.error.statusCode===404)
</script>
<template>
  <div class="shell detail-page"><div class="section-kicker">/ {{error.statusCode}}</div>
    <h1>{{isNotFound ? 'Страница не найдена / Page not found' : 'Сайт временно недоступен / Site temporarily unavailable'}}</h1>
    <p class="hero-description">{{isNotFound ? 'Вернитесь на главную страницу.' : 'Проверьте, запущен ли backend Django и настроена ли база данных. Check the Django backend connection.'}}</p>
    <button class="btn primary" @click="clearError({redirect:'/'})">На главную / Home</button>
  </div>
</template>
