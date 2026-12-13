export default defineI18nConfig(() => ({
  legacy: false,
  locale: 'ru',
  messages: {
    ru: {
      nav: { work: 'Проекты', about: 'Обо мне', services: 'Услуги', contact: 'Контакты' },
      hero: { eyebrow: 'ОТКРЫТ К ИНТЕРЕСНЫМ ПРОЕКТАМ', titleA: 'Создаю', titleB: 'веб-продукты', titleC: 'от идеи до запуска.', desc: 'Backend и full-stack разработка. Проектирую API, создаю веб-приложения и автоматизирую сложные процессы.', cta: 'Обсудить проект', work: 'Посмотреть работы' },
      stats: { focus: 'Основной фокус', focusValue: 'Backend & API', stack: 'Основной стек', stackValue: 'Python · Go · Vue', approach: 'Подход', approachValue: 'Чистая архитектура' },
      work: { eyebrow: 'ИЗБРАННЫЕ РАБОТЫ', title: 'Проекты, которыми я занимался', desc: 'Не просто список технологий — реальные задачи, инженерные решения и результат.', all: 'Все проекты', details: 'Подробнее' },
      about: { eyebrow: 'НЕМНОГО ОБО МНЕ', title: 'Инженерный подход к разработке.', desc: 'Мне интересно создавать не только работающий интерфейс, но и надёжную систему за ним: продуманную архитектуру, понятный API и код, который можно развивать.', point1: 'Внимание к архитектуре и качеству кода', point2: 'Интерес к backend, безопасности и ML', point3: 'Готовность разбираться в сложных задачах' },
      services: { eyebrow: 'ЧЕМ МОГУ ПОМОЧЬ', title: 'Отдельные задачи и разработка под ключ', api: 'Backend и REST API', apiDesc: 'Разработка API, бизнес-логики и интеграций на Python / Django.', web: 'Веб-приложения', webDesc: 'Frontend на Vue и серверная часть для полноценных веб-продуктов.', automation: 'Автоматизация и инструменты', automationDesc: 'Скрипты, обработка данных и небольшие внутренние сервисы.' },
      contact: { eyebrow: 'ЕСТЬ ИДЕЯ?', title: 'Давайте обсудим ваш проект.', desc: 'Расскажите о задаче — вместе определим подходящий следующий шаг.', button: 'Написать мне', email: 'Email' },
      footer: 'Сделано с вниманием к деталям.'
    },
    en: {
      nav: { work: 'Work', about: 'About', services: 'Services', contact: 'Contact' },
      hero: { eyebrow: 'OPEN TO INTERESTING PROJECTS', titleA: 'Building', titleB: 'web products', titleC: 'from idea to launch.', desc: 'Backend and full-stack development. I design APIs, build web applications and automate complex workflows.', cta: 'Discuss a project', work: 'View selected work' },
      stats: { focus: 'Main focus', focusValue: 'Backend & API', stack: 'Core stack', stackValue: 'Python · Go · Vue', approach: 'Approach', approachValue: 'Clean architecture' },
      work: { eyebrow: 'SELECTED WORK', title: 'Projects I have worked on', desc: 'Not just a list of technologies — real problems, engineering decisions and outcomes.', all: 'All projects', details: 'Explore project' },
      about: { eyebrow: 'A LITTLE ABOUT ME', title: 'An engineering mindset.', desc: 'I enjoy building more than a working interface: I care about the system behind it — thoughtful architecture, clear APIs and maintainable code.', point1: 'Focus on architecture and code quality', point2: 'Interested in backend, security and ML', point3: 'Enjoy solving challenging problems' },
      services: { eyebrow: 'WHAT I CAN HELP WITH', title: 'From focused tasks to full builds', api: 'Backend & REST APIs', apiDesc: 'APIs, business logic and integrations with Python / Django.', web: 'Web applications', webDesc: 'Vue frontends and backend systems for complete web products.', automation: 'Automation & tools', automationDesc: 'Scripts, data processing and lightweight internal tools.' },
      contact: { eyebrow: 'HAVE AN IDEA?', title: 'Let’s discuss your project.', desc: 'Tell me what you are trying to build — we can figure out the right next step.', button: 'Get in touch', email: 'Email' },
      footer: 'Made with attention to detail.'
    }
  }
}))