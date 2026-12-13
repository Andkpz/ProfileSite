
<script setup lang="ts">
const { t, locale } = useI18n()
const switchLocalePath = useSwitchLocalePath()

const projects = computed(() =>
  locale.value === 'ru'
    ? [
        {
          n: '01',
          title: 'Phishing URL Detector',
          category: 'SECURITY / GO',
          desc: 'Многоэтапная проверка URL: репутация, структура адреса, TLS, возраст домена и анализ страницы.',
          tags: ['Go', 'HTTP', 'TLS', 'RDAP'],
          tone: 'violet',
          href: '#contact'
        },
        {
          n: '02',
          title: 'Customer Request Classifier',
          category: 'MACHINE LEARNING / PYTHON',
          desc: 'Классификация обращений пользователей с использованием NLP и моделей машинного обучения.',
          tags: ['Python', 'Flask', 'FastText', 'scikit-learn'],
          tone: 'blue',
          href: '#contact'
        },
        {
          n: '03',
          title: 'MainCinema',
          category: 'FULL-STACK / DJANGO + VUE',
          desc: 'Веб-приложение с каталогом фильмов, авторизацией и административным управлением контентом.',
          tags: ['Django', 'DRF', 'Vue', 'JWT'],
          tone: 'cyan',
          href: '#contact'
        }
      ]
    : [
        {
          n: '01',
          title: 'Phishing URL Detector',
          category: 'SECURITY / GO',
          desc: 'Multi-stage URL inspection covering reputation, URL structure, TLS, domain age and page analysis.',
          tags: ['Go', 'HTTP', 'TLS', 'RDAP'],
          tone: 'violet',
          href: '#contact'
        },
        {
          n: '02',
          title: 'Customer Request Classifier',
          category: 'MACHINE LEARNING / PYTHON',
          desc: 'Customer request classification powered by NLP techniques and machine learning models.',
          tags: ['Python', 'Flask', 'FastText', 'scikit-learn'],
          tone: 'blue',
          href: '#contact'
        },
        {
          n: '03',
          title: 'MainCinema',
          category: 'FULL-STACK / DJANGO + VUE',
          desc: 'A web application featuring a movie catalogue, authentication and content administration.',
          tags: ['Django', 'DRF', 'Vue', 'JWT'],
          tone: 'cyan',
          href: '#contact'
        }
      ]
)

useSeoMeta({
  title: computed(() =>
    locale.value === 'ru'
      ? 'Портфолио разработчика — Backend & Full-stack'
      : 'Developer Portfolio — Backend & Full-stack'
  ),
  description: computed(() =>
    locale.value === 'ru'
      ? 'Backend и full-stack разработка на Python, Django, Go и Vue.'
      : 'Backend and full-stack development with Python, Django, Go and Vue.'
  )
})
</script>

<template>
  <div class="site-shell">
    <!-- HEADER -->
    <header class="topbar">
      <NuxtLink to="/" class="brand">
        <span class="brand-mark">D</span>
        <span>dev<span class="muted">.portfolio</span></span>
      </NuxtLink>

      <nav class="desktop-nav">
        <a href="#work">{{ t('nav.work') }}</a>
        <a href="#about">{{ t('nav.about') }}</a>
        <a href="#services">{{ t('nav.services') }}</a>
      </nav>

      <div class="nav-actions">
        <NuxtLink
          :to="switchLocalePath(locale === 'ru' ? 'en' : 'ru')"
          class="lang-switch"
        >
          {{ locale === 'ru' ? 'EN' : 'RU' }}
        </NuxtLink>

        <a href="#contact" class="button button-small">
          {{ t('nav.contact') }}
          <span>↗</span>
        </a>
      </div>
    </header>

    <main>
      <!-- HERO -->
      <section class="hero section-wrap">
        <div class="hero-copy">
          <div class="eyebrow">
            <span class="status-dot"></span>
            {{ t('hero.eyebrow') }}
          </div>

          <h1>
            {{ t('hero.titleA') }}
            <span class="gradient-text">{{ t('hero.titleB') }}</span>
            <br>
            {{ t('hero.titleC') }}
          </h1>

          <p class="hero-desc">
            {{ t('hero.desc') }}
          </p>

          <div class="hero-actions">
            <a href="#contact" class="button">
              {{ t('hero.cta') }}
              <span>↗</span>
            </a>

            <a href="#work" class="text-link">
              {{ t('hero.work') }}
              <span>↓</span>
            </a>
          </div>

          <div class="hero-meta">
            <div>
              <span class="meta-label">{{ t('stats.focus') }}</span>
              <strong>{{ t('stats.focusValue') }}</strong>
            </div>

            <div>
              <span class="meta-label">{{ t('stats.stack') }}</span>
              <strong>{{ t('stats.stackValue') }}</strong>
            </div>

            <div>
              <span class="meta-label">{{ t('stats.approach') }}</span>
              <strong>{{ t('stats.approachValue') }}</strong>
            </div>
          </div>
        </div>

        <!-- CODE ILLUSTRATION -->
        <div class="hero-art" aria-label="Abstract code illustration">
          <div class="orbit orbit-one"></div>
          <div class="orbit orbit-two"></div>
          <div class="glow"></div>

          <div class="code-card">
            <div class="code-top">
              <div class="window-dots">
                <i></i>
                <i></i>
                <i></i>
              </div>

              <span>backend.py</span>
              <span class="code-status">● running</span>
            </div>

            <div class="code-body">
              <div>
                <em>01</em>
                <span class="code-purple">class</span>
                <span class="code-blue">Solution</span>:
              </div>

              <div>
                <em>02</em>
                &nbsp;&nbsp;<span class="code-purple">def</span>
                <span class="code-yellow">build</span>(self):
              </div>

              <div>
                <em>03</em>
                &nbsp;&nbsp;&nbsp;&nbsp;problem =
                <span class="code-green">"your idea"</span>
              </div>

              <div>
                <em>04</em>
                &nbsp;&nbsp;&nbsp;&nbsp;system =
                <span class="code-blue">Architecture</span>()
              </div>

              <div>
                <em>05</em>
                &nbsp;&nbsp;&nbsp;&nbsp;<span class="code-purple">return</span>
                system.solve(problem)
              </div>

              <div class="code-cursor">
                <em>06</em>
                <span></span>
              </div>
            </div>

            <div class="code-bottom">
              <span>● API ready</span>
              <span>UTF-8&nbsp; · &nbsp;Python</span>
            </div>
          </div>

          <div class="floating-chip chip-one">
            <span class="chip-icon">⌘</span>
            <span>
              <b>Clean code</b>
              <small>Built to scale</small>
            </span>
          </div>

          <div class="floating-chip chip-two">
            <span class="chip-icon chip-green">↗</span>
            <span>
              <b>API first</b>
              <small>Reliable systems</small>
            </span>
          </div>

          <div class="art-caption">
            THINK · BUILD · IMPROVE
          </div>
        </div>
      </section>

      <!-- PROJECTS -->
      <section id="work" class="section-wrap work-section">
        <div class="section-heading">
          <div>
            <div class="eyebrow">{{ t('work.eyebrow') }}</div>
            <h2>{{ t('work.title') }}</h2>
            <p>{{ t('work.desc') }}</p>
          </div>

          <a href="#contact" class="text-link desktop-only">
            {{ t('work.all') }}
            <span>↗</span>
          </a>
        </div>

        <div class="project-grid">
          <article
            v-for="project in projects"
            :key="project.n"
            class="project-card"
            :class="`tone-${project.tone}`"
          >
            <div class="project-visual">
              <div class="visual-grid"></div>
              <div class="visual-orb"></div>

              <div class="visual-window">
                <div class="visual-window-top">
                  <i></i>
                  <i></i>
                  <i></i>
                  <span>{{ project.title.toLowerCase().replaceAll(' ', '-') }}</span>
                </div>

                <div v-if="project.n === '01'" class="scan-ui">
                  <div class="scan-label">
                    URL ANALYSIS
                    <b>● COMPLETE</b>
                  </div>

                  <div class="scan-url">
                    https://example-domain.dev
                  </div>

                  <div class="scan-score">
                    <strong>24</strong>
                    <small>/ 100<br>RISK SCORE</small>
                  </div>

                  <div class="scan-line">
                    <i></i>
                  </div>

                  <div class="scan-foot">
                    TLS verified
                    <span>Domain checked</span>
                  </div>
                </div>

                <div v-else-if="project.n === '02'" class="ml-ui">
                  <div class="ml-bars">
                    <i></i>
                    <i></i>
                    <i></i>
                    <i></i>
                    <i></i>
                    <i></i>
                    <i></i>
                    <i></i>
                  </div>

                  <div class="ml-label">
                    CLASSIFICATION MODEL
                  </div>

                  <div class="ml-result">
                    <span>✓</span>
                    <b>Request classified</b>
                  </div>
                </div>

                <div v-else class="cinema-ui">
                  <div class="movie-posters">
                    <i></i>
                    <i></i>
                    <i></i>
                  </div>

                  <div class="cinema-lines">
                    <i></i>
                    <i></i>
                    <i></i>
                  </div>

                  <div class="cinema-label">
                    MOVIE CATALOGUE
                  </div>
                </div>
              </div>

              <span class="project-number">{{ project.n }}</span>
            </div>

            <div class="project-info">
              <div class="project-category">
                {{ project.category }}
              </div>

              <h3>{{ project.title }}</h3>

              <p>{{ project.desc }}</p>

              <div class="tag-list">
                <span v-for="tag in project.tags" :key="tag">
                  {{ tag }}
                </span>
              </div>

              <a :href="project.href" class="project-link">
                {{ t('work.details') }}
                <span>↗</span>
              </a>
            </div>
          </article>
        </div>
      </section>

      <!-- ABOUT -->
      <section id="about" class="section-wrap about-section">
        <div class="about-mark">
          <div class="about-monogram">D<span>.</span></div>

          <div class="about-caption">
            BACKEND<br>
            MINDED<br>
            DEVELOPER
          </div>
        </div>

        <div class="about-copy">
          <div class="eyebrow">{{ t('about.eyebrow') }}</div>

          <h2>{{ t('about.title') }}</h2>

          <p>{{ t('about.desc') }}</p>

          <ul>
            <li>{{ t('about.point1') }}</li>
            <li>{{ t('about.point2') }}</li>
            <li>{{ t('about.point3') }}</li>
          </ul>
        </div>
      </section>

      <!-- SERVICES -->
      <section id="services" class="section-wrap services-section">
        <div class="section-heading">
          <div>
            <div class="eyebrow">{{ t('services.eyebrow') }}</div>
            <h2>{{ t('services.title') }}</h2>
          </div>
        </div>

        <div class="services-grid">
          <article class="service-card">
            <div class="service-icon">⌘</div>

            <h3>{{ t('services.api') }}</h3>

            <p>{{ t('services.apiDesc') }}</p>

            <span class="service-index">01 / BACKEND</span>
          </article>

          <article class="service-card">
            <div class="service-icon">▱</div>

            <h3>{{ t('services.web') }}</h3>

            <p>{{ t('services.webDesc') }}</p>

            <span class="service-index">02 / FULL-STACK</span>
          </article>

          <article class="service-card">
            <div class="service-icon">⌁</div>

            <h3>{{ t('services.automation') }}</h3>

            <p>{{ t('services.automationDesc') }}</p>

            <span class="service-index">03 / TOOLS</span>
          </article>
        </div>
      </section>

      <!-- CONTACT -->
      <section id="contact" class="section-wrap contact-section">
        <div class="contact-panel">
          <div class="contact-decoration"></div>

          <div class="eyebrow">
            {{ t('contact.eyebrow') }}
          </div>

          <h2>{{ t('contact.title') }}</h2>

          <p>{{ t('contact.desc') }}</p>

          <a
            class="button button-light"
            href="mailto:hello@example.com"
          >
            {{ t('contact.button') }}
            <span>↗</span>
          </a>

          <div class="contact-note">
            EMAIL
            <span>hello@example.com</span>
          </div>
        </div>
      </section>
    </main>

    <!-- FOOTER -->
    <footer class="footer section-wrap">
      <NuxtLink to="/" class="brand">
        <span class="brand-mark">D</span>
        <span>dev<span class="muted">.portfolio</span></span>
      </NuxtLink>

      <span>{{ t('footer') }}</span>

      <span>
        © {{ new Date().getFullYear() }} ·
        {{ locale === 'ru' ? 'Все права защищены' : 'All rights reserved' }}
      </span>
    </footer>
  </div>
</template>
