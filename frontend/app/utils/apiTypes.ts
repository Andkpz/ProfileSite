export type ProfileText = {
  hero1: string; hero2: string; heroDesc: string; approach: string
  aboutHeadline: string; aboutDesc: string; contactTitle: string; contactDesc: string
}
export type Profile = {
  role: string; telegram_username: string; ru: ProfileText; en: ProfileText
}
export type ProjectContent = {
  short: string; problem: string; solution: string; role: string
  features: string[]; flow: string[]; note: string
}
export type Project = {
  slug: string; name: string; type: string; theme: string; stack: string[]
  photos: string[]; image_url: string; github_url: string; demo_url: string
  ru: ProjectContent; en: ProjectContent
}
export type Service = {
  slug: string; icon: 'web'|'api'|'automation'; stack: string; price_from: number | null
  ru: { title: string; desc: string }; en: { title: string; desc: string }
}
export type Skill = { name: string; category: 'backend'|'frontend'|'tools' }
export type PortfolioPayload = { articles: Article[]; profile: Profile; projects: Project[]; services: Service[]; skills: Skill[] }

type Translation = { title:string; summary:string; category:string; minutes:number; html?:string }
export type Article = {
  slug:string; cover:string; tags:string[]; published_at:string
  ru:Translation; en:Translation
}
