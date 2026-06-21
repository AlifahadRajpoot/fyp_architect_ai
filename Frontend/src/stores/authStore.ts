import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { User } from '@/types'

interface AuthState {
  token: string | null
  user: User | null
  setAuth: (token: string, user: User) => void
  setUser: (user: User) => void
  logout: () => void
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      token: null,
      user: null,
      setAuth: (token, user) => {
        localStorage.setItem('access_token', token)
        set({ token, user })
      },
      setUser: (user) => set({ user }),
      logout: () => {
        localStorage.removeItem('access_token')
        set({ token: null, user: null })
      },
    }),
    {
      name: 'architect-auth',
      partialize: (state) => ({ token: state.token, user: state.user }),
    }
  )
)

interface DesignWorkspaceState {
  activeRunId: string | null
  activeDesignRequestId: string | null
  streamingContent: string
  isStreaming: boolean
  setActiveRun: (runId: string | null, designRequestId?: string | null) => void
  appendStreamContent: (chunk: string) => void
  setStreaming: (streaming: boolean) => void
  clearStream: () => void
}

export const useDesignStore = create<DesignWorkspaceState>((set) => ({
  activeRunId: null,
  activeDesignRequestId: null,
  streamingContent: '',
  isStreaming: false,
  setActiveRun: (runId, designRequestId = null) =>
    set({ activeRunId: runId, activeDesignRequestId: designRequestId }),
  appendStreamContent: (chunk) =>
    set((state) => ({ streamingContent: state.streamingContent + chunk })),
  setStreaming: (isStreaming) => set({ isStreaming }),
  clearStream: () => set({ streamingContent: '', isStreaming: false }),
}))
