<script setup lang="ts">
import {copy,routeFor,type Lang} from '~/utils/content'
defineProps<{lang:Lang}>()
</script>
<template><footer class="footer"><div class="shell footer-inner"><NuxtLink class="brand" :to="routeFor(lang)"><span class="brand-symbol">d<span>.</span></span><span>dev<span class="brand-dim">/portfolio</span></span></NuxtLink><span>{{copy[lang].footer}} · © 2026</span><a href="#top" class="back-top">{{lang==='ru'?'Наверх':'Back to top'}} <span>↑</span></a></div></footer></template>
