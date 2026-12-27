<script setup lang="ts">
import {copy,routeFor,type Lang} from '~/utils/content'
const props=defineProps<{lang:Lang}>()
const {data,error} = await usePortfolio()
if (error.value || !data.value) throw createError({statusCode:503,statusMessage:'Portfolio backend unavailable',fatal:true})
const portfolio = computed(()=>data.value!)
const projects = computed(()=>portfolio.value.projects)
const c=computed(()=>({...copy[props.lang],...portfolio.value.profile[props.lang],role:portfolio.value.profile.role}))
const telegramUsername = computed(()=>portfolio.value.profile.telegram_username.trim().replace(/^@/, ''))
const telegramUrl = computed(()=>/^[A-Za-z0-9_]{1,32}$/.test(telegramUsername.value) ? 'https://t.me/' + telegramUsername.value : '')
const services=computed(()=>portfolio.value.services)
const serviceIcons={web:'▣',api:'{ }',automation:'⌁'}
const skillGroups=computed(()=>(['backend','frontend','tools'] as const).map(category=>({
  category, title: {backend:'Backend',frontend:'Frontend',tools:'Tools'}[category],
  skills: portfolio.value.skills.filter(s=>s.category===category)
})).filter(g=>g.skills.length))
useSeoMeta({title:()=>c.value.seo,description:()=>c.value.heroDesc,ogTitle:()=>c.value.seo,ogDescription:()=>c.value.heroDesc})
usePortfolioHead(()=>props.lang,()=>'/')
</script>
<template>
<div id="top">
<SiteHeader :lang="lang"/>
<main>
<section class="shell hero">
  <div class="hero-copy">
    <div class="eyebrow"><span class="signal"></span>{{lang==='en' && c.role==='Частный веб-разработчик' ? 'Freelance web developer' : c.role}}</div>
    <h1>{{c.hero1}} <span>{{c.hero2}}</span></h1>
    <p class="hero-description">{{c.heroDesc}}</p>
    <div class="hero-actions"><a class="btn primary"  :href="telegramUrl || '#contact'">{{c.contact}}</a><a class="btn outline" href="#projects">{{c.view}}</a></div>
    <div class="hero-stack"><span v-for="item in c.benefits" :key="item">{{item}}</span></div>
  </div>
  <div class="hero-graphic" aria-hidden="true">
    <div class="grid-background"></div>
    <div class="architecture-card">
      <div class="architecture-top"><div class="dots"><i></i><i></i><i></i></div>{{c.flowTitle}}</div>
      <div class="diagram">
        <template v-for="([title,desc],i) in c.flow" :key="title">
          <div v-if="i" class="connector"></div>
          <div class="diagram-node">
            <span class="node-mark lime">0{{i+1}}</span>
            <div><b>{{title}}</b><small>{{desc}}</small></div>
          </div>
        </template>
      </div>
    </div>
    <span class="graphic-footer">{{c.approach}}</span>
  </div>
</section>
<section class="shell section services-section" id="services">
  <div class="section-head"><div><div class="section-kicker">/ SERVICES</div><h2>{{c.serviceTitle}}</h2></div><p>{{c.serviceDesc}}</p></div>
  <div class="services-grid"><article class="service-card" v-for="s in services" :key="s.slug"><div class="service-icon" aria-hidden="true">{{serviceIcons[s.icon]}}</div><h3>{{s[lang].title}}</h3><p>{{s[lang].desc}}</p><strong v-if="s.price_from != null">{{lang==='ru'?'от':'from'}} {{s.price_from.toLocaleString(lang==='ru'?'ru-RU':'en-US')}} ₽</strong><span v-else>{{s.stack}}</span></article></div>
</section>
<section class="shell section" id="projects">
  <div class="section-head"><div><div class="section-kicker">/ PORTFOLIO</div><h2>{{c.works}}</h2></div><p>{{c.worksDesc}}</p></div>
  <div class="projects-grid">
    <article v-for="project in projects" :key="project.slug" class="project-card">
      <NuxtLink :to="routeFor(lang,'/projects/'+project.slug)" class="project-image-link" :aria-label="project.name"><ProjectVisual :theme="project.theme" :label="(project.photos[0] || project.image_url) ? project.name : c.demo" :image="(project.photos[0] || project.image_url)"/></NuxtLink>
      <div class="project-body"><span class="project-type">{{project.type}}</span><h3><NuxtLink :to="routeFor(lang,'/projects/'+project.slug)">{{project.name}}</NuxtLink></h3><p>{{project[lang].short}}</p><div class="tags"><span v-for="tag in project.stack" :key="tag">{{tag}}</span></div><ProjectLinks :project="project" :lang="lang"/><NuxtLink class="case-link" :to="routeFor(lang,'/projects/'+project.slug)">{{c.case}} <span>+</span></NuxtLink></div>
    </article>
  </div>
</section>
<section class="shell section process-section"><div class="section-head"><div><div class="section-kicker">/ PROCESS</div><h2>{{c.process}}</h2></div></div><div class="process-grid"><article v-for="(s,i) in c.steps" :key="s[0]"><span class="step-number">0{{i+1}}</span><h3>{{s[0]}}</h3><p>{{s[1]}}</p></article></div></section>
<section class="shell section about-section" id="about">
  <div class="about-left"><div class="section-kicker">/ ABOUT</div><h2>{{c.about}}</h2><p class="about-statement">{{c.aboutHeadline}}</p></div>
  <div class="about-right"><p>{{c.aboutDesc}}</p><h3>{{c.skills}}</h3><div class="skill-groups"><div v-for="group in skillGroups" :key="group.category"><small>{{group.title}}</small><div class="tags"><span v-for="skill in group.skills" :key="skill.name">{{skill.name}}</span></div></div></div></div>
</section>
<section class="shell section faq">
  <div class="section-head"><h2>{{c.faqTitle}}</h2></div>
  <details v-for="[question,answer] in c.faq" :key="question">
    <summary>{{question}}</summary>
    <p>{{answer}}</p>
  </details>
</section>
<ArticleList v-if="portfolio.articles?.length" :lang="lang" :items="portfolio.articles.slice(0,3)" preview/>
<section id="contact" class="shell section contact-section">
  <div class="contact-panel">
    <div class="contact-copy">
      <div class="section-kicker">/ CONTACT</div>
      <h2>{{c.contactTitle}}</h2>
      <p>{{c.contactDesc}}</p>
    </div>
    <div class="telegram-contact">
      <div class="telegram-heading"><span class="telegram-mark" aria-hidden="true">✦</span><h3>Telegram</h3></div>
      <div class="telegram-handle">{{ telegramUrl ? '@' + telegramUsername : c.telegramPlaceholder }}</div>
      <a v-if="telegramUrl" :href="telegramUrl" class="btn primary" target="_blank" rel="noopener noreferrer">{{c.telegramButton}}</a>
      <p v-else class="contact-note">{{c.telegramMissing}}</p>
    </div>
  </div>
</section>
</main><SiteFooter :lang="lang"/>
</div>
</template>


<style scoped>
.hero h1 { font-size:clamp(2rem,4.7vw,4.9rem); line-height:1.08; letter-spacing:-.055em; text-wrap:balance }
.hero-stack { font:inherit; font-size:.88rem }
.service-card { display:flex; flex-direction:column }
.service-card strong { margin-top:auto; color:var(--lime); font-size:1.25rem }
.process-grid { grid-template-columns:repeat(4,minmax(0,1fr)) }
.faq details { border-top:1px solid var(--border); padding:20px 0 }
.faq summary { cursor:pointer; font-size:1.12rem; font-weight:600 }
.faq summary::marker { color:var(--lime) }
.faq p { margin-top:12px; max-width:64ch }
@media(max-width:940px){.process-grid {grid-template-columns:1fr 1fr}}
@media(max-width:720px){.hero h1 {font-size:clamp(2rem,9vw,3.8rem)} .process-grid {grid-template-columns:1fr}}
</style>
