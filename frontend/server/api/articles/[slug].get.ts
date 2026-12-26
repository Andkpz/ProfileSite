import type { Article } from '../../../app/utils/apiTypes'

export default defineEventHandler(async event => {
  const slug = getRouterParam(event, 'slug') || ''
  if (!/^[\w-]+$/.test(slug)) throw createError({ statusCode: 404 })
  const base = String(useRuntimeConfig(event).djangoApiBase).replace(/\/+$/, '')
  try {
    return await $fetch<Article>(base + '/articles/' + slug + '/', { retry: 0, timeout: 8000 })
  } catch (error: any) {
    throw createError({ statusCode: error.statusCode === 404 ? 404 : 503 })
  }
})
