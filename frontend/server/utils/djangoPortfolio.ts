import type { H3Event } from 'h3'
import type { PortfolioPayload } from '../../app/utils/apiTypes'
export async function fetchDjangoPortfolio(event: H3Event): Promise<PortfolioPayload> {
  const config = useRuntimeConfig(event)
  const base = String(config.djangoApiBase).replace(/\/+$/, '')
  try {
    const data = await $fetch<PortfolioPayload>(base + '/portfolio/', {
      timeout: 8000, retry: 0, headers: { Accept: 'application/json' }
    })
    if (!data?.profile || !Array.isArray(data.projects) || !Array.isArray(data.services) || !Array.isArray(data.skills)) {
      throw new Error('Invalid portfolio response')
    }
    return data
  } catch {
    // Don't silently show stale hardcoded projects when the backend is offline.
    throw createError({ statusCode: 503, statusMessage: 'Portfolio backend unavailable' })
  }
}
