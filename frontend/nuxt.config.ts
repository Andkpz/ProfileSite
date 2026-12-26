export default defineNuxtConfig({
  compatibilityDate: '2026-12-20',
  ssr: true,
  runtimeConfig: {
    djangoApiBase: 'http://127.0.0.1:8000/api/v1',
    public: { siteUrl: 'http://localhost:3000' }
  },
  devtools: { enabled: false },
  css: ['~/assets/css/main.css'],
  app: { head: { meta: [{ name: 'theme-color', content: '#161715' }], link: [{ rel: 'icon', href: '/favicon.svg' }] } }
})
