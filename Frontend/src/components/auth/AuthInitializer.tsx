import { useEffect } from 'react'
import { useAuthStore } from '@/stores/authStore'
import { getMe } from '@/api/auth'

export function AuthInitializer() {
  const token = useAuthStore((s) => s.token)
  const setUser = useAuthStore((s) => s.setUser)

  useEffect(() => {
    if (token) {
      localStorage.setItem('access_token', token)
      getMe()
        .then(setUser)
        .catch(() => {
          /* handled by interceptor */
        })
    }
  }, [token, setUser])

  return null
}
