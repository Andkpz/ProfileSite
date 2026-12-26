import { fetchDjangoPortfolio } from '../utils/djangoPortfolio'
export default defineEventHandler(async (event) => {
  setHeader(event, 'Cache-Control', 'no-store')
  return await fetchDjangoPortfolio(event)
})
