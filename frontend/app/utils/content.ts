export type Lang = 'ru' | 'en'
export const routeFor = (lang: Lang, path = '/') => (lang === 'en' ? '/en' : '') + (path === '/' && lang === 'en' ? '' : path)
export const copy = {
  "ru": {
    "nav": [
      "Проекты",
      "Услуги",
      "Обо мне"
    ],
    "contact": "Обсудить проект",
    "view": "Смотреть работы",
    "focus": "Backend · Web · Automation",
    "works": "Избранные проекты",
    "worksDesc": "От информационной безопасности до машинного обучения и full-stack разработки.",
    "case": "О проекте",
    "demo": "Концепт интерфейса",
    "serviceTitle": "Чем могу помочь",
    "serviceDesc": "Технические решения для небольших команд и бизнеса.",
    "about": "Обо мне",
    "skills": "Технологии",
    "process": "Как я работаю",
    "steps": [
      [
        "Понимаю задачу",
        "Уточняю цель, требования и ограничения."
      ],
      [
        "Проектирую решение",
        "Выбираю архитектуру и подходящие инструменты."
      ],
      [
        "Разрабатываю и проверяю",
        "Реализую функциональность, тестирую и готовлю к запуску."
      ]
    ],
    "telegramPlaceholder": "@your_username",
    "telegramButton": "Написать в Telegram",
    "telegramMissing": "Контакт Telegram пока не указан.",
    "footer": "Портфолио разработчика",
    "back": "Все проекты",
    "problem": "Задача",
    "solution": "Решение",
    "roleTitle": "Мой вклад",
    "features": "Функциональность",
    "architecture": "Архитектура",
    "next": "Следующий проект",
    "talk": "Обсудить похожую задачу"
  },
  "en": {
    "nav": [
      "Projects",
      "Services",
      "About"
    ],
    "contact": "Discuss a project",
    "view": "Explore my work",
    "focus": "Backend · Web · Automation",
    "works": "Selected projects",
    "worksDesc": "From information security to machine learning and full-stack development.",
    "case": "Project details",
    "demo": "Interface concept",
    "serviceTitle": "How I can help",
    "serviceDesc": "Technical solutions for small teams and businesses.",
    "about": "About me",
    "skills": "Tech stack",
    "process": "How I work",
    "steps": [
      [
        "Understand the task",
        "Clarify goals, requirements and constraints."
      ],
      [
        "Design the solution",
        "Choose architecture and suitable tools."
      ],
      [
        "Build and validate",
        "Implement, test and prepare for launch."
      ]
    ],
    "telegramPlaceholder": "@your_username",
    "telegramButton": "Message on Telegram",
    "telegramMissing": "Telegram contact has not been added yet.",
    "footer": "Developer portfolio",
    "back": "All projects",
    "problem": "The problem",
    "solution": "The solution",
    "roleTitle": "My contribution",
    "features": "Features",
    "architecture": "Architecture",
    "next": "Next project",
    "talk": "Discuss a similar task"
  }
}
