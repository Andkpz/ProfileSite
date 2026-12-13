
export default defineNuxtConfig({
  // Версия Nuxt
  compatibilityDate: '2026-12-13',

  // Подключение глобальных стилей
  css: [
    '~/assets/css/main.css'
  ],

  // Модули
  modules: [
    '@nuxtjs/i18n',
    '@nuxtjs/tailwindcss'
  ],

  // Настройки локализации
  i18n: {
    defaultLocale: 'ru',
    strategy: 'prefix_except_default',

    locales: [
      {
        code: 'ru',
        language: 'ru-RU',
        name: 'Русский'
      },
      {
        code: 'en',
        language: 'en-US',
        name: 'English'
      }
    ]
  },

  // Настройки приложения
  app: {
    head: {
      htmlAttrs: {
        lang: 'ru'
      },
      title: 'Developer Portfolio',
      meta: [
        {
          name: 'viewport',
          content: 'width=device-width, initial-scale=1'
        },
        {
          name: 'theme-color',
          content: '#08080a'
        },
        {
          name: 'description',
          content: 'Backend & Full-stack Developer Portfolio'
        }
      ]
    }
  },

  // Настройки TypeScript
  typescript: {
    strict: true
  },

  // DevTools
  devtools: {
    enabled: true
  }
})
