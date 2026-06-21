import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Code, Database, FileText, GitBranch, Layers, TrendingUp } from 'lucide-react'
import { getArtifacts } from '@/api/runs'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { ScrollArea } from '@/components/ui/scroll-area'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { ARTIFACT_TYPES } from '@/lib/config'
import type { Artifact } from '@/types'

const iconMap = {
  FileText,
  Layers,
  Database,
  Code,
  GitBranch,
  TrendingUp,
} as const

interface ArtifactsPanelProps {
  runId: string | null
}

function renderArtifactContent(content: Artifact['content']): string {
  if (typeof content === 'string') return content
  if (content && typeof content === 'object') {
    const values = Object.values(content)
    if (values.length === 1 && typeof values[0] === 'string') return values[0]
    return JSON.stringify(content, null, 2)
  }
  return 'No content available'
}

export function ArtifactsPanel({ runId }: ArtifactsPanelProps) {
  const [activeTab, setActiveTab] = useState<string>(ARTIFACT_TYPES[0]?.id ?? 'requirements')

  const { data: artifacts = [], isLoading } = useQuery({
    queryKey: ['artifacts', runId],
    queryFn: () => getArtifacts(runId!),
    enabled: !!runId,
  })

  const artifactsByType = artifacts.reduce<Record<string, Artifact>>((acc, artifact) => {
    acc[artifact.artifact_type] = artifact
    return acc
  }, {})

  if (!runId) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Artifacts</CardTitle>
          <CardDescription>Submit a design to view generated artifacts</CardDescription>
        </CardHeader>
      </Card>
    )
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Design artifacts</CardTitle>
        <CardDescription>Requirements, architecture, database, API, diagrams, and scaling</CardDescription>
      </CardHeader>
      <CardContent>
        <Tabs value={activeTab} onValueChange={setActiveTab}>
          <TabsList className="flex h-auto flex-wrap gap-1">
            {ARTIFACT_TYPES.map((type) => {
              const Icon = iconMap[type.icon as keyof typeof iconMap] ?? FileText
              return (
                <TabsTrigger key={type.id} value={type.id} className="gap-1.5">
                  <Icon className="h-3.5 w-3.5" />
                  {type.label}
                </TabsTrigger>
              )
            })}
          </TabsList>

          {ARTIFACT_TYPES.map((type) => {
            const artifact = artifactsByType[type.id]
            return (
              <TabsContent key={type.id} value={type.id}>
                {isLoading ? (
                  <p className="py-8 text-center text-sm text-muted-foreground">Loading artifacts...</p>
                ) : artifact ? (
                  <ScrollArea className="h-[360px] rounded-lg border bg-muted/30 p-4">
                    <pre className="whitespace-pre-wrap break-words text-sm">
                      {renderArtifactContent(artifact.content)}
                    </pre>
                  </ScrollArea>
                ) : (
                  <p className="py-8 text-center text-sm text-muted-foreground">
                    No {type.label.toLowerCase()} artifact yet
                  </p>
                )}
              </TabsContent>
            )
          })}
        </Tabs>
      </CardContent>
    </Card>
  )
}
