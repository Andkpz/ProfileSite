
export default defineI18nConfig(() => ({
  legacy: false,
  locale: 'ru',
  fallbackLocale: 'ru',

  messages: {
    ru: {
      nav: {
        work: 'Проекты',
        about: 'Обо мне',
        services: 'Услуги',
        contact: 'Связаться'
      },

      hero: {
        eyebrow: 'Разработчик веб-приложений',
        titleA: 'Создаю',
        titleB: 'цифровые',
        titleC: 'решения',
        desc: 'Разрабатываю современные веб-приложения, надёжные backend-системы и инструменты для решения реальных задач.',
        cta: 'Связаться со мной',
        work: 'Мои проекты'
      },

      stats: {
        focus: 'СПЕЦИАЛИЗАЦИЯ',
        focusValue: 'Backend-разработка',
        stack: 'ТЕХНОЛОГИИ',
        stackValue: 'Python · Go · Vue',
        approach: 'ПОДХОД',
        approachValue: 'Качество и надёжность'
      },

      work: {
        eyebrow: 'ИЗБРАННЫЕ РАБОТЫ',
        title: 'Мои проекты',
        desc: 'Практические проекты, в которых я применяю свои знания и изучаю новые технологии.',
        all: 'Обсудить проект',
        details: 'Подробнее'
      },

      about: {
        eyebrow: 'НЕМНОГО ОБО МНЕ',
        title: 'Разработка с вниманием к деталям',
        desc: 'Я занимаюсь backend и full-stack разработкой. Мне интересно создавать не просто работающие приложения, а продуманные системы с понятной архитектурой.',
        point1: 'Разработка серверной логики и API',
        point2: 'Работа с базами данных и интеграциями',
        point3: 'Создание современных веб-интерфейсов'
      },

      services: {
        eyebrow: 'ЧЕМ Я МОГУ ПОМОЧЬ',
        title: 'Мои услуги',
        api: 'Backend и API',
        apiDesc: 'Разработка серверной логики, REST API, авторизации и интеграций.',
        web: 'Веб-приложения',
        webDesc: 'Создание полноценных веб-приложений с использованием современных технологий.',
        automation: 'Автоматизация',
        automationDesc: 'Разработка скриптов, инструментов и решений для автоматизации задач.'
      },

      contact: {
        eyebrow: 'ЕСТЬ ИДЕЯ?',
        title: 'Давайте обсудим ваш проект',
        desc: 'Расскажите о своей задаче — вместе найдём подходящее техническое решение.',
        button: 'Написать мне'
      },

      footer: 'Разработано с вниманием к деталям'
    },

    en: {
      nav: {
        work: 'Projects',
        about: 'About',
        services: 'Services',
        contact: 'Contact'
      },

      hero: {
        eyebrow: 'Web application developer',
        titleA: 'Building',
        titleB: 'digital',
        titleC: 'solutions',
        desc: 'I build modern web applications, reliable backend systems and tools that solve real-world problems.',
        cta: 'Contact me',
        work: 'View projects'
      },

      stats: {
        focus: 'SPECIALIZATION',
        focusValue: 'Backend development',
        stack: 'TECHNOLOGIES',
        stackValue: 'Python · Go · Vue',
        approach: 'APPROACH',
        approachValue: 'Quality and reliability'
      },

      work: {
        eyebrow: 'SELECTED WORK',
        title: 'My projects',
        desc: 'Practical projects where I apply my skills and explore new technologies.',
        all: 'Discuss a project',
        details: 'View details'
      },

      about: {
        eyebrow: 'ABOUT ME',
        title: 'Development with attention to detail',
        desc: 'I focus on backend and full-stack development. I enjoy building not just functional applications, but well-designed systems with clear architecture.',
        point1: 'Backend logic and API development',
        point2: 'Database design and integrations',
        point3: 'Modern web interface development'
      },

      services: {
        eyebrow: 'WHAT I CAN DO',
        title: 'My services',
        api: 'Backend and APIs',
        apiDesc: 'Development of backend logic, REST APIs, authentication and integrations.',
        web: 'Web applications',
        webDesc: 'Building complete web applications using modern technologies.',
        automation: 'Automation',
        automationDesc: 'Development of scripts, tools and solutions to automate tasks.'
      },

      contact: {
        eyebrow: 'HAVE AN IDEA?',
        title: "Let's discuss your project",
        desc: "Tell me about your task and we'll find the right technical solution together.",
        button: 'Contact me'
      },

      footer: 'Built with attention to detail'
    }
  }
}))
