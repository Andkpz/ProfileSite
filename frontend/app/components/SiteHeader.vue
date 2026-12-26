<script setup lang="ts">
import { copy, routeFor, type Lang } from '~/utils/content'
const props = defineProps<{lang:Lang; path?:string}>()
const c = computed(()=>copy[props.lang])
const { data: portfolio } = useNuxtData('portfolio-content')
const menu = ref(false)
const home = computed(()=>routeFor(props.lang))
const alt = computed(()=>routeFor(props.lang==='ru'?'en':'ru',props.path || '/'))
</script>
<template>
<header class="header">
  <div class="shell header-inner">
    <NuxtLink :to="home" class="brand" aria-label="Portfolio home"><span class="brand-symbol">d<span>.</span></span><span>dev<span class="brand-dim">/portfolio</span></span></NuxtLink>
    <nav class="nav" :class="{open: menu}" aria-label="Navigation">
      <NuxtLink v-for="(label,i) in c.nav" :key="label" :to="home+'#'+['projects','services','about'][i]" @click="menu=false">{{label}}</NuxtLink>
      <NuxtLink v-if="portfolio?.articles?.length" :to="routeFor(lang,'/articles')" @click="menu=false">{{lang==='ru'?'Статьи':'Articles'}}</NuxtLink>
    </nav>
    <div class="header-actions">
      <NuxtLink class="language" :to="alt" :aria-label="lang==='ru'?'Switch to English':'Переключить на русский'"><span :class="{current:lang==='ru'}">RU</span><span class="slash">/</span><span :class="{current:lang==='en'}">EN</span></NuxtLink>
      <NuxtLink class="btn btn-small outline header-cta" :to="home+'#contact'">{{c.contact}}</NuxtLink>
      <button class="menu-toggle" @click="menu=!menu" :aria-expanded="menu" :aria-label="menu?'Close menu':'Open menu'"><span></span><span></span></button>
    </div>
  </div>
</header>
</template>

