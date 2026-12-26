import {routeFor, type Lang} from '~/utils/content'
export function usePortfolioHead(lang: () => Lang, path: () => string) {
  const config = useRuntimeConfig()
  const origin = String(config.public.siteUrl || '').replace(/\/$/, '')
  useHead(() => {
    const current = lang()
    const route = path()
    const links = origin ? [
      {rel:'canonical',href:origin+routeFor(current,route)},
      {rel:'alternate',hreflang:'ru',href:origin+routeFor('ru',route)},
      {rel:'alternate',hreflang:'en',href:origin+routeFor('en',route)},
      {rel:'alternate',hreflang:'x-default',href:origin+routeFor('ru',route)}
    ] : []
    return {htmlAttrs:{lang:current},link:links}
  })
}
