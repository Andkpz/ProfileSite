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
</script>
<template><div id="top"><SiteHeader :lang="lang" :path="'/projects/'+project.slug"/><main class="shell detail-page">
<NuxtLink class="breadcrumb" :to="routeFor(lang)+'#projects'">‹ {{c.back}}</NuxtLink>
<div class="detail-hero"><div><p class="section-kicker">/ {{project.type}}</p><h1>{{project.name}}</h1><p class="hero-description">{{project[lang].short}}</p><div class="tags"><span v-for="tag in project.stack" :key="tag">{{tag}}</span></div></div><ProjectVisual :theme="project.theme" :label="project.image_url ? project.name : c.demo" :image="project.image_url"/></div>
<div class="detail-content"><section><h2>{{c.problem}}</h2><p>{{project[lang].problem}}</p></section><section><h2>{{c.solution}}</h2><p>{{project[lang].solution}}</p></section><section><h2>{{c.roleTitle}}</h2><p>{{project[lang].role}}</p></section><section><h2>{{c.features}}</h2><ul><li v-for="feature in project[lang].features" :key="feature">{{feature}}</li></ul></section></div>
<section class="detail-architecture"><h2>{{c.architecture}}</h2><div class="flow"><template v-for="(s,i) in project[lang].flow" :key="s"><div class="flow-node">{{s}}</div><span v-if="i!==project[lang].flow.length-1" aria-hidden="true">→</span></template></div><p class="detail-note">{{project[lang].note}}</p></section>
<div class="project-external-links" v-if="project.github_url || project.demo_url"><a v-if="project.github_url" class="btn outline" :href="project.github_url" target="_blank" rel="noopener noreferrer">GitHub</a><a v-if="project.demo_url" class="btn outline" :href="project.demo_url" target="_blank" rel="noopener noreferrer">{{lang==='ru'?'Демонстрация':'Live demo'}}</a></div><div class="detail-bottom"><NuxtLink class="btn primary" :to="routeFor(lang)+'#contact'">{{c.talk}}</NuxtLink><NuxtLink v-if="next" class="next-link" :to="routeFor(lang,'/projects/'+next.slug)"><small>{{c.next}}</small><strong>{{next.name}} +</strong></NuxtLink></div>
</main><SiteFooter :lang="lang"/></div></template>
