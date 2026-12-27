<script setup lang="ts">
import {copy,routeFor,type Lang} from '~/utils/content'
const props=defineProps<{lang:Lang;slug:string}>()
const {data,error}=await usePortfolio()
if(error.value||!data.value) throw createError({statusCode:503,statusMessage:'Portfolio backend unavailable',fatal:true})
const projects=data.value.projects
const project=projects.find(p=>p.slug===props.slug)
if(!project) throw createError({statusCode:404,statusMessage:'Project not found',fatal:true})
const c=computed(()=>copy[props.lang])
const next=projects.length>1 ? projects[(projects.indexOf(project)+1)%projects.length] : undefined
useSeoMeta({title:()=>project.name+' — '+c.value.footer,description:()=>project[props.lang].short,ogTitle:project.name,ogDescription:()=>project[props.lang].short})
usePortfolioHead(()=>props.lang,()=>'/projects/'+project.slug)
const images = [...project.photos, project.image_url].filter(Boolean)
const selected = ref(0)
</script>
<template><div id="top"><SiteHeader :lang="lang" :path="'/projects/'+project.slug"/><main class="shell detail-page">
<NuxtLink class="breadcrumb" :to="routeFor(lang)+'#projects'">‹ {{c.back}}</NuxtLink>
<div class="detail-hero"><div><p class="section-kicker">/ {{project.type}}</p><h1>{{project.name}}</h1><p class="hero-description">{{project[lang].short}}</p><div class="tags"><span v-for="tag in project.stack" :key="tag">{{tag}}</span></div><ProjectLinks :project="project" :lang="lang"/></div><div v-if="images.length" class="gallery">
  <a :href="images[selected]" target="_blank" rel="noopener noreferrer">
    <ProjectVisual :theme="project.theme" :label="project.name" :image="images[selected]"/>
  </a>
  <div v-if="images.length > 1" class="thumbnails">
    <button v-for="(url,i) in images" :key="url" :aria-pressed="selected === i" @click="selected=i">
      <img :src="url" :alt="project.name+' '+(i+1)">
    </button>
  </div>
</div>
<ProjectVisual v-else :theme="project.theme" :label="c.demo"/></div>
<div class="detail-content"><section><h2>{{c.problem}}</h2><p>{{project[lang].problem}}</p></section><section><h2>{{c.solution}}</h2><p>{{project[lang].solution}}</p></section><section><h2>{{c.roleTitle}}</h2><p>{{project[lang].role}}</p></section><section><h2>{{c.features}}</h2><ul><li v-for="feature in project[lang].features" :key="feature">{{feature}}</li></ul></section></div>
<section class="detail-architecture"><h2>{{c.architecture}}</h2><div class="flow"><template v-for="(s,i) in project[lang].flow" :key="s"><div class="flow-node">{{s}}</div><span v-if="i!==project[lang].flow.length-1" aria-hidden="true">→</span></template></div><p class="detail-note">{{project[lang].note}}</p></section>
<div class="detail-bottom"><NuxtLink class="btn primary" :to="routeFor(lang)+'#contact'">{{c.talk}}</NuxtLink><NuxtLink v-if="next" class="next-link" :to="routeFor(lang,'/projects/'+next.slug)"><small>{{c.next}}</small><strong>{{next.name}} +</strong></NuxtLink></div>
</main><SiteFooter :lang="lang"/></div></template>

<style scoped>
.gallery { min-width:0 }
.gallery a { display:block; cursor:zoom-in }
.thumbnails { display:flex; gap:8px; overflow:auto; margin-top:12px }
.thumbnails button { border:2px solid transparent; padding:2px; border-radius:6px; cursor:pointer }
.thumbnails [aria-pressed=true] { border-color:var(--lime) }
.thumbnails img { display:block; width:84px; height:54px; object-fit:cover }
</style>
