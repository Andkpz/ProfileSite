<script setup lang="ts">
import { routeFor, type Lang } from '~/utils/content'
import type { Article } from '~/utils/apiTypes'
const props = defineProps<{ lang:Lang; slug?:string }>()
const { data, error } = await usePortfolio()
if (error.value || !data.value) throw createError({statusCode:503})
if (!data.value.articles.length) throw createError({statusCode:404})
const article = shallowRef<Article>()
if (props.slug) {
  const result = await useFetch<Article>('/api/articles/' + encodeURIComponent(props.slug))
  if (!result.data.value) throw createError({statusCode:result.error.value?.statusCode || 503})
  article.value = result.data.value
}
const path = props.slug ? '/articles/' + props.slug : '/articles'
const label = props.lang === 'ru' ? 'Статьи' : 'Articles'
const t = computed(() => article.value?.[props.lang])
const title = t.value?.title || label
const description = t.value?.summary || (props.lang==='ru'?'Статьи о веб-разработке':'Articles about web development')
usePortfolioHead(() => props.lang, () => path)
useSeoMeta({ title, description, ogTitle:title, ogDescription:description,
  ogType:article.value?'article':'website', ogImage:article.value?.cover || undefined })
</script>
<template>
<div>
  <SiteHeader :lang="lang" :path="path"/>
  <main>
    <article v-if="article && t" class="shell section reading">
      <NuxtLink :to="routeFor(lang,'/articles')">← {{label}}</NuxtLink>
      <div class="section-kicker">{{t.category}} · {{article.published_at.slice(0,10)}} · {{t.minutes}} {{lang==='ru'?'мин':'min'}}</div>
      <h1>{{t.title}}</h1>
      <p class="lead">{{t.summary}}</p>
      <img v-if="article.cover" :src="article.cover" alt="">
      <div class="prose" v-html="t.html"/>
      <div class="tags"><span v-for="tag in article.tags" :key="tag">{{tag}}</span></div>
    </article>
    <ArticleList v-else-if="data" :lang="lang" :items="data.articles"/>
  </main>
  <SiteFooter :lang="lang"/>
</div>
</template>
<style>
.reading{max-width:760px;overflow-wrap:anywhere;font-size:18px;line-height:1.75}
.reading .section-kicker{margin-top:3rem}
.reading h1{font-size:clamp(34px,5vw,62px);line-height:1.1}
.reading h2{font-size:1.7em;margin-top:2em}
.reading .lead,.reading blockquote{color:var(--muted)}
.reading img{max-width:100%;border-radius:16px}
.reading a{color:var(--lime);text-decoration:underline}
.reading pre,.reading table{display:block;overflow:auto;background:var(--panel);padding:1em;border-radius:12px}
.reading code{font:0.9em/1.6 var(--mono);background:var(--panel)}
.reading td,.reading th{padding:.5em;border:1px solid var(--border)}
.reading blockquote{border-left:3px solid var(--lime);margin:1em 0;padding-left:1em}
</style>
