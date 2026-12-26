<script setup lang="ts">
defineProps<{theme:string; label:string; image?:string}>()
</script>
<template>
<div class="project-visual" :class="theme" :aria-label="label">
  <img v-if="image" class="project-screenshot" :src="image" :alt="label" loading="lazy"/>
  <template v-else>
  <div class="visual-caption">{{label}}</div>
  <div v-if="theme==='security'" class="mock security-mock" aria-hidden="true">
    <div class="mock-header"><span class="mock-brand"><i class="tiny-shield">✓</i> phish<span>detector</span></span><span class="micro">URL intelligence</span></div>
    <div class="scan-input"><span>https://example.test</span><b>SCAN</b></div>
    <div class="risk-area"><div class="gauge"><div><strong>24</strong><small>RISK SCORE</small></div></div><div class="scan-results"><small>ANALYSIS RESULTS</small><span><i></i> URL structure <b>Checked</b></span><span><i></i> TLS certificate <b>Valid</b></span><span><i></i> Domain age <b>Checked</b></span><span><i></i> Reputation <b>Checked</b></span></div></div>
    <div class="mock-footer"><span>Analysis complete</span><span>● Example report</span></div>
  </div>
  <div v-else-if="theme==='ml'" class="mock ml-mock" aria-hidden="true">
    <div class="mock-header"><span class="mock-brand">intent<span>.ai</span></span><span class="micro">Text classification</span></div>
    <div class="ml-query">“What is the status of my order?”</div>
    <div class="ml-prediction"><small>PREDICTED INTENT</small><strong>Order status</strong></div>
    <div class="ml-bars"><span>Order status <i><b style="width:91%"></b></i></span><span>Support <i><b style="width:32%"></b></i></span><span>Delivery <i><b style="width:19%"></b></i></span></div>
    <div class="mock-footer"><span>Illustrative inference</span><span>● NLP</span></div>
  </div>
  <div v-else class="mock cinema-mock" aria-hidden="true">
    <div class="mock-header"><span class="mock-brand">MAIN<span>CINEMA</span></span><span class="micro">Browse&nbsp; · &nbsp;Account</span></div>
    <div class="cinema-title">Discover films <span>Catalogue</span></div>
    <div class="poster-grid"><div class="poster poster-a"><i></i><b>AFTER<br>HOURS</b></div><div class="poster poster-b"><i></i><b>HORIZON</b></div><div class="poster poster-c"><i></i><b>THE<br>FUTURE</b></div></div>
    <div class="mock-footer"><span>Browse by genre</span><span>● Catalogue</span></div>
  </div>
  </template>
</div>
</template>
