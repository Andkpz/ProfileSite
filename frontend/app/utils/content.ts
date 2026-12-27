export type Lang = 'ru' | 'en'
export const routeFor = (lang: Lang, path = '/') => (lang === 'en' ? '/en' : '') + (path === '/' && lang === 'en' ? '' : path)
export const copy = {
  "ru": {
    "nav": [
      "Услуги",
      "Проекты",
      "Обо мне"
    ],
    "contact": "Обсудить проект",
    "view": "Смотреть работы",
    "focus": "Backend · Web · Automation",
    "works": "Примеры работ",
    "worksDesc": "Посмотрите интерфейсы моих учебных и личных проектов. В каждом примере я объясняю задачу и показываю, как её решил.",
    "case": "О проекте",
    "demo": "Концепт интерфейса",
    "serviceTitle": "Услуги и цены",
    "serviceDesc": "Цены указаны для базовой версии. До начала работы согласуем функции, сроки и итоговую стоимость.",
    "about": "Обо мне",
    "skills": "Технологии",
    "process": "Как проходит разработка",
    "steps": [
      [
        "Знакомство",
        "Расскажите о бизнесе и о том, что хотите упростить для клиентов."
      ],
      [
        "Согласование",
        "Предложу структуру, перечислю функции и согласую с вами цену и сроки."
      ],
      [
        "Разработка",
        "Покажу рабочую версию, соберу ваши замечания и внесу правки."
      ],
      [
        "Запуск",
        "Проверю работу на телефоне и компьютере, размещу проект на сервере и покажу, как им пользоваться."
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
    "talk": "Обсудить похожую задачу",
    "faqTitle": "Частые вопросы",
    "faq": [
      [
        "Как узнать точную стоимость?",
        "Пришлите список нужных страниц и функций. Я уточню детали и посчитаю стоимость до начала работы."
      ],
      [
        "Можно начать без технического задания?",
        "Да. Опишите задачу своими словами. Например, «хочу принимать заявки на пробные занятия из соцсетей»."
      ],
      [
        "Сайт будет работать на телефоне?",
        "Да, я адаптирую страницы для смартфонов, планшетов и компьютеров."
      ],
      [
        "Можно получать заявки в Telegram?",
        "Да, подключу форму к Telegram. После отправки заявки вы получите сообщение с данными, которые оставил клиент."
      ],
      [
        "Домен и хостинг входят в цену?",
        "Обычно они оплачиваются отдельно. Помогу выбрать тариф и заранее уточню расходы на продление."
      ]
    ],
    "benefits": [
      "Прямой контакт",
      "Цена до старта",
      "Показ до запуска"
    ],
    "flow": [
      [
        "Клиент",
        "Выбирает услугу"
      ],
      [
        "Форма на сайте",
        "Имя и телефон"
      ],
      [
        "Telegram",
        "Вы получаете заявку"
      ]
    ],
    "flowTitle": "Запись на услугу",
    "seo": "Разработка сайтов и Telegram-ботов на заказ | Частный веб-разработчик"
  },
  "en": {
    "nav": [
      "Services",
      "Projects",
      "About"
    ],
    "contact": "Discuss a project",
    "view": "Explore my work",
    "focus": "Backend · Web · Automation",
    "works": "Sample projects",
    "worksDesc": "Explore my personal and learning projects. Each case study shows the interface, the problem and how I solved it.",
    "case": "Project details",
    "demo": "Interface concept",
    "serviceTitle": "Services and pricing",
    "serviceDesc": "Prices cover the basic version. We’ll agree on features, timing and the total cost before work begins.",
    "about": "About me",
    "skills": "Tech stack",
    "process": "How we’ll work together",
    "steps": [
      [
        "Introduction",
        "Tell me about your business and what you want to make easier for customers."
      ],
      [
        "Scope",
        "We’ll agree on the structure, features, fee and timeline."
      ],
      [
        "Development",
        "Review a working version and share your feedback so I can make changes."
      ],
      [
        "Launch",
        "I’ll test on mobile and desktop, deploy the project and show you how to use it."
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
    "talk": "Discuss a similar task",
    "faqTitle": "Frequently asked questions",
    "faq": [
      [
        "How do I get a quote?",
        "Send me the pages and features you need. I’ll clarify the details and quote the total before we start."
      ],
      [
        "Do I need a written brief?",
        "No. Start with a simple goal, such as collecting trial lesson bookings from social media."
      ],
      [
        "Will the site work on mobile?",
        "Yes. I adapt the layout for phones, tablets and desktops."
      ],
      [
        "Can I receive enquiries in Telegram?",
        "Yes. I can connect your form to Telegram so each submission sends you a message with the customer’s details."
      ],
      [
        "Are hosting and a domain included?",
        "These usually cost extra. I’ll help you choose a plan and check renewal fees upfront."
      ]
    ],
    "benefits": [
      "Direct contact",
      "Upfront pricing",
      "Preview before launch"
    ],
    "flow": [
      [
        "Customer",
        "Chooses a service"
      ],
      [
        "Booking form",
        "Name and phone"
      ],
      [
        "Telegram",
        "You receive the request"
      ]
    ],
    "flowTitle": "Service booking",
    "seo": "Custom websites and Telegram bots | Freelance web developer"
  }
}
