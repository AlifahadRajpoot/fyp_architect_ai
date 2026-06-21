import { apiClient } from './client'
import type { ApiResponse, Artifact, DesignRun, MentorHistory, RunStatus } from '@/types'

export async function getRun(runId: string) {
  const response = await apiClient.get<ApiResponse<DesignRun>>(`/runs/${runId}`)
  return response.data.data
}

export async function getRunStatus(runId: string) {
  const response = await apiClient.get<ApiResponse<RunStatus>>(`/runs/${runId}/status`)
  return response.data.data
}

export async function getArtifacts(runId: string) {
  const response = await apiClient.get<{ message: string; data: Artifact[] }>(
    `/artifacts/${runId}`
  )
  return response.data.data
}

export async function getArtifactsByType(runId: string, artifactType: string) {
  const response = await apiClient.get<{ message: string; data: Artifact[] }>(
    `/artifacts/${runId}/type/${artifactType}`
  )
  return response.data.data
}

export async function getMentorHistory(runId: string) {
  const response = await apiClient.get<{ message: string; data: MentorHistory }>(
    `/mentor/history/${runId}`
  )
  return response.data.data
}
