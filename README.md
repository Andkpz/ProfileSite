# Developer Portfolio — first prototype

A Nuxt 4 + Vue 3 portfolio landing page prototype with RU/EN switching.

## Run locally
1. Install Node.js 20+ (or a current LTS release).
2. In this directory run:
   ```bash
   npm install
   npm run dev
   ```
3. Open the local URL printed by Nuxt.

## Prototype notes
- This is a frontend-only prototype. Project content is currently mock data.
- Replace `hello@example.com` in `app/pages/index.vue` with your public contact address.
- Replace the generic brand/monogram with your preferred display name.
- Project cards currently point to the contact section; dedicated case-study pages and Django API integration are next steps.
- RU/EN locale routing is configured with `@nuxtjs/i18n`.
- Tailwind module is included in the stack; the current visual prototype uses custom CSS for precise layout.

## Planned next integration
Django REST Framework endpoints can provide projects, articles and contact form handling. Keep business logic and persistence in Django; use Nuxt for rendering and presentation.
