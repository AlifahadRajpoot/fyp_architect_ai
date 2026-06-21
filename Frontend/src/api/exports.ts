import { API_URL } from '@/lib/config'
import { apiClient } from './client'
import type { ExportResult } from '@/types'

export async function exportPdf(runId: string, sections: string[]) {
  const response = await apiClient.post<{ message: string; data: ExportResult }>(
    '/exports/pdf',
    { run_id: runId, sections }
  )
  return response.data.data
}

export async function exportMarkdown(runId: string, sections: string[]) {
  const response = await apiClient.post<{ message: string; data: ExportResult }>(
    '/exports/markdown',
    { run_id: runId, sections }
  )
  return response.data.data
}

export async function getExportStatus(exportId: string) {
  const response = await apiClient.get<ExportResult>(`/exports/${exportId}`)
  return response.data
}

export function getExportDownloadUrl(exportId: string): string {
  const token = localStorage.getItem('access_token')
  return `${API_URL}/exports/${exportId}/download${token ? `?token=${token}` : ''}`
}

export async function downloadExport(exportId: string, filename?: string) {
  const response = await apiClient.get(`/exports/${exportId}/download`, {
    responseType: 'blob',
  })

  const blob = new Blob([response.data])
  const url = window.URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = filename ?? `export-${exportId}`
  document.body.appendChild(link)
  link.click()
  link.remove()
  window.URL.revokeObjectURL(url)
}
