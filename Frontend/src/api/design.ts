import { API_URL } from '@/lib/config'
import type { DesignOptions, ExamplePrompt } from '@/types'

function getAuthHeaders(): HeadersInit {
  const token = localStorage.getItem('access_token')
  return {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
  }
}

export async function getExamplePrompts(): Promise<ExamplePrompt[]> {
  const response = await fetch(`${API_URL}/design/example-prompts`)
  const json = await response.json()
  return json.data ?? []
}

export interface DesignSubmitPayload {
  conversation_id: string
  prompt: string
  options?: DesignOptions
}

export interface DesignRefinePayload {
  conversation_id: string
  design_request_id: string
  prompt: string
  refine_section?: string | null
}

export interface DesignRegeneratePayload {
  conversation_id: string
  design_request_id: string
  prompt: string
  section?: string | null
  additional_notes?: string | null
}

export async function streamDesignRequest(
  endpoint: 'submit' | 'refine' | 'regenerate',
  payload: DesignSubmitPayload | DesignRefinePayload | DesignRegeneratePayload,
  onEvent: (event: string | undefined, data: unknown) => void,
  signal?: AbortSignal
): Promise<void> {
  const response = await fetch(`${API_URL}/design/${endpoint}`, {
    method: 'POST',
    headers: getAuthHeaders(),
    body: JSON.stringify(payload),
    signal,
  })

  if (!response.ok) {
    const error = await response.text()
    throw new Error(error || `Design request failed (${response.status})`)
  }

  await consumeSSE(response, onEvent)
}

async function consumeSSE(
  response: Response,
  onEvent: (event: string | undefined, data: unknown) => void
): Promise<void> {
  const reader = response.body?.getReader()
  if (!reader) throw new Error('No response body')

  const decoder = new TextDecoder()
  let buffer = ''
  let currentEvent: string | undefined

  while (true) {
    const { done, value } = await reader.read()
    if (done) break

    buffer += decoder.decode(value, { stream: true })
    const lines = buffer.split('\n')
    buffer = lines.pop() ?? ''

    for (const line of lines) {
      if (line.startsWith('event:')) {
        currentEvent = line.slice(6).trim()
      } else if (line.startsWith('data:')) {
        const raw = line.slice(5).trim()
        try {
          onEvent(currentEvent, JSON.parse(raw))
        } catch {
          onEvent(currentEvent, raw)
        }
        currentEvent = undefined
      }
    }
  }
}

export async function streamMentorQuestion(
  payload: { run_id: string; thread_id: string; question: string },
  onEvent: (event: string | undefined, data: unknown) => void,
  signal?: AbortSignal
): Promise<void> {
  const response = await fetch(`${API_URL}/mentor/ask`, {
    method: 'POST',
    headers: getAuthHeaders(),
    body: JSON.stringify(payload),
    signal,
  })

  if (!response.ok) {
    const error = await response.text()
    throw new Error(error || `Mentor request failed (${response.status})`)
  }

  await consumeSSE(response, onEvent)
}
