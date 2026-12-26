<script setup lang="ts">
import type { Article } from '~/utils/apiTypes'
import { routeFor, type Lang } from '~/utils/content'
defineProps<{ items:Article[]; lang:Lang; preview?:boolean }>()
</script>
<template>
<section class="shell section">
  <div class="section-head">
    <div><div class="section-kicker">/ BLOG</div>
      <component :is="preview?'h2':'h1'">{{lang==='ru'?'Статьи':'Articles'}}</component>
    </div>
    <NuxtLink v-if="preview" class="btn outline" :to="routeFor(lang,'/articles')">{{lang==='ru'?'Все статьи':'All articles'}} ↗</NuxtLink>
  </div>
  <div class="projects-grid">
    <NuxtLink v-for="a in items" :key="a.slug" class="project-card" :to="routeFor(lang,'/articles/'+a.slug)">
      <img v-if="a.cover" :src="a.cover" loading="lazy" alt="">
      <div class="project-body">
        <span class="project-type">{{a[lang].category}} · {{a.published_at.slice(0,10)}} · {{a[lang].minutes}} {{lang==='ru'?'мин':'min'}}</span>
        <h3>{{a[lang].title}} ↗</h3>
        <p>{{a[lang].summary}}</p>
        <div class="tags"><span v-for="tag in a.tags" :key="tag">{{tag}}</span></div>
      </div>
    </NuxtLink>
  </div>
</section>
</template>
<style scoped>
img{width:100%;aspect-ratio:16/9;object-fit:cover}
.project-card{overflow-wrap:anywhere;min-width:0}
.project-card:hover h3{color:var(--lime)}
</style>
