import type { PortfolioPayload } from '~/utils/apiTypes'
// Same-origin Nitro endpoint works during SSR and in the browser.
export function usePortfolio() {
  return useFetch<PortfolioPayload>('/api/portfolio', { key: 'portfolio-content' })
}
