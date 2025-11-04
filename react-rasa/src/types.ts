export type RasaResponseMessage = {
  recipient_id?: string
  text?: string
  image?: string
  buttons?: Array<{ title: string; payload: string }>
  attachment?: any
  custom?: any
}

export type ChatMessage = {
  id: string
  role: 'user' | 'bot'
  text?: string
  image?: string
  buttons?: Array<{ title: string; payload: string }>
  ts: number
}
