export interface ApiResponse<T> {
  message?: string
  status?: string
  data: T
}

export interface User {
  id: string
  email: string
  username: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
  expires_in?: number
}

export interface Conversation {
  id: string
  title: string
  thread_id: string
  created_at: string
  updated_at?: string
  message_count?: number
  last_message_preview?: string | null
}

export interface ConversationListData {
  items: Conversation[]
  total: number
  limit: number
  offset: number
}

export interface Message {
  id: string
  role: string
  content: string
  design_run_id?: string | null
  created_at: string
}

export interface DesignOptions {
  include_diagrams?: boolean
  include_scaling?: boolean
  diagram_style?: string
}

export interface ExamplePrompt {
  title: string
  prompt: string
}

export interface DesignRun {
  id: string
  status: string
  current_node?: string | null
  progress_percentage?: number
  error_message?: string | null
  conversation_id?: string
  thread_id?: string
  design_request_id?: string
  created_at?: string
  started_at?: string
  completed_at?: string | null
}

export interface RunStatus {
  run_id: string
  status: string
  progress: {
    current_node: string | null
    completed_nodes: string[]
    percentage: number
  }
  started_at?: string
  completed_at?: string | null
  error?: string | null
}

export interface Artifact {
  id: string
  artifact_type: string
  content: Record<string, unknown> | string
  version?: number
  created_at: string
}

export interface MentorHistoryItem {
  id: string
  question: string
  answer: string | null
  created_at: string
}

export interface MentorHistory {
  run_id: string
  conversation_id: string
  history: MentorHistoryItem[]
}

export interface ExportResult {
  export_id: string
  status: string
  download_url?: string | null
  file_path?: string | null
  created_at?: string
}

export interface StreamEvent {
  event?: string
  data: unknown
}

export interface DesignStreamPayload {
  run_id?: string
  event?: Record<string, unknown>
  status?: string
}
