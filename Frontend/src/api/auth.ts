import { apiClient } from './client'
import type { ApiResponse, TokenResponse, User } from '@/types'

export async function registerUser(data: {
  email: string
  username: string
  password: string
}) {
  const response = await apiClient.post<ApiResponse<User>>('/auth/register', data)
  return response.data
}

export async function loginUser(email: string, password: string) {
  const formData = new URLSearchParams()
  formData.append('username', email)
  formData.append('password', password)

  const response = await apiClient.post<TokenResponse>('/auth/login', formData, {
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  })
  return response.data
}

export async function getMe() {
  const response = await apiClient.get<ApiResponse<User>>('/auth/me')
  return response.data.data
}

export async function getUserProfile() {
  const response = await apiClient.get<ApiResponse<User>>('/users/profile')
  return response.data.data
}

export async function deleteUser(userId: string) {
  const response = await apiClient.delete<ApiResponse<{ id: string; deleted: boolean }>>(
    `/users/${userId}`
  )
  return response.data
}
