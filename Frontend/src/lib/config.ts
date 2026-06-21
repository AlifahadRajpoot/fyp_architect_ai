export const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000'

export const EXPORT_SECTIONS = [
  { id: 'requirements', label: 'Requirements' },
  { id: 'architecture', label: 'Architecture' },
  { id: 'database_schema', label: 'Database Schema' },
  { id: 'api_spec', label: 'API Specification' },
  { id: 'diagram', label: 'Diagram' },
  { id: 'scaling', label: 'Scaling' },
  { id: 'mentor', label: 'Mentor Q&A' },
] as const

export const ARTIFACT_TYPES = [
  { id: 'requirements', label: 'Requirements', icon: 'FileText' },
  { id: 'architecture', label: 'Architecture', icon: 'Layers' },
  { id: 'database', label: 'Database', icon: 'Database' },
  { id: 'api', label: 'API Spec', icon: 'Code' },
  { id: 'diagram', label: 'Diagram', icon: 'GitBranch' },
  { id: 'scaling', label: 'Scaling', icon: 'TrendingUp' },
] as const
