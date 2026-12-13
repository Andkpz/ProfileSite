export default defineNuxtConfig({
  compatibilityDate: '2026-12-13',
  devtools: { enabled: true },
  modules: ['@nuxtjs/tailwindcss', '@nuxtjs/i18n'],
  css: ['~/assets/css/main.css'],
  i18n: {
    strategy: 'prefix_except_default',
    defaultLocale: 'ru',
    locales: [
      { code: 'ru', language: 'ru-RU', name: 'Русский' },
      { code: 'en', language: 'en-US', name: 'English' }
    ],
    vueI18n: './i18n.config.ts'
  },
  app: {
    head: {
      htmlAttrs: { lang: 'ru' },
      title: 'Developer Portfolio — Backend & Full-stack Developer',
      meta: [
        { name: 'description', content: 'Портфолио backend и full-stack разработчика. Python, Django, Go, Vue.' },
        { name: 'theme-color', content: '#09090b' }
      ]
    }
  }
})