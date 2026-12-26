import { fetchDjangoPortfolio } from '../utils/djangoPortfolio'
const xmlEntities: Record<string, string> = {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}
const xmlEscape = (s: string) => s.replace(/[&<>"']/g, ch => xmlEntities[ch] || ch)
export default defineEventHandler(async (event) => {
  const portfolio = await fetchDjangoPortfolio(event)
  const origin = String(useRuntimeConfig(event).public.siteUrl).replace(/\/$/, '')
  const paths = ['/', '/en', ...portfolio.projects.flatMap(p => ['/projects/' + encodeURIComponent(p.slug), '/en/projects/' + encodeURIComponent(p.slug)])]
  if (portfolio.articles.length) {
    for (const prefix of ['', '/en']) {
      paths.push(prefix + '/articles', ...portfolio.articles.map(a => prefix + '/articles/' + encodeURIComponent(a.slug)))
    }
  }
  setHeader(event, 'Content-Type', 'application/xml; charset=utf-8')
  return '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + paths.map(path => '<url><loc>' + xmlEscape(origin + path) + '</loc></url>').join('') + '</urlset>'
})

