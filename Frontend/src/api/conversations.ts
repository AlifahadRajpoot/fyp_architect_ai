import { apiClient } from './client'
import type { ApiResponse, Conversation, ConversationListData, Message } from '@/types'

export async function createConversation(title: string) {
  const response = await apiClient.post<{ message: string; data: Conversation }>(
    '/conversations/create',
    { title }
  )
  return response.data.data
}

export async function getAllConversations() {
  const response = await apiClient.get<{ message: string; data: ConversationListData | Conversation[] }>(
    '/conversations/all'
  )
  const data = response.data.data
  if (Array.isArray(data)) return data
  return data.items ?? []
}

export async function getConversation(conversationId: string) {
  const response = await apiClient.get<{ message: string; data: Conversation }>(
    `/conversations/${conversationId}`
  )
  return response.data.data
}

export async function updateConversation(conversationId: string, title: string) {
  const response = await apiClient.put<{ message: string; data: Conversation }>(
    `/conversations/${conversationId}`,
    { title }
  )
  return response.data.data
}

export async function deleteConversation(conversationId: string) {
  const response = await apiClient.delete<{ message: string; data: Conversation }>(
    `/conversations/${conversationId}`
  )
  return response.data.data
}

export async function getMessages(conversationId: string) {
  const response = await apiClient.get<ApiResponse<Message[] | { items: Message[] }>>(
    `/conversations/${conversationId}/messages`
  )
  const data = response.data.data
  if (Array.isArray(data)) return data
  return data.items ?? []
}
