export default defineEventHandler(async event => {
  const id = getRouterParam(event, 'id')
  if (!id || !/^\d+$/.test(id)) throw createError({ statusCode: 404 })
  const base = useRuntimeConfig(event).djangoApiBase.replace(/\/+$/, '')
  const response = await fetch(`${base}/photos/${id}/`)
  const type = response.headers.get('content-type') || ''
  if (!response.ok || !/^image\/(png|jpeg|webp|gif|avif)$/i.test(type)) {
    throw createError({ statusCode: 404 })
  }
  setHeader(event, 'Content-Type', type)
  setHeader(event, 'X-Content-Type-Options', 'nosniff')
  return sendStream(event, response.body!)
})
