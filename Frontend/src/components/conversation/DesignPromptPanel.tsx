import { useEffect, useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Loader2, Sparkles } from 'lucide-react'
import { getExamplePrompts, streamDesignRequest } from '@/api/design'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Label } from '@/components/ui/label'
import { Switch } from '@/components/ui/switch'
import { Textarea } from '@/components/ui/textarea'
import { useDesignStore } from '@/stores/authStore'

interface DesignPromptPanelProps {
  conversationId: string
  threadId: string
  designRequestId?: string | null
  onComplete: (runId: string) => void
}

export function DesignPromptPanel({
  conversationId,
  threadId,
  designRequestId,
  onComplete,
}: DesignPromptPanelProps) {
  const [prompt, setPrompt] = useState('')
  const [includeDiagrams, setIncludeDiagrams] = useState(true)
  const [includeScaling, setIncludeScaling] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const { isStreaming, setStreaming, appendStreamContent, clearStream, setActiveRun } = useDesignStore()

  const { data: examples = [] } = useQuery({
    queryKey: ['example-prompts'],
    queryFn: getExamplePrompts,
  })

  useEffect(() => {
    return () => clearStream()
  }, [clearStream])

  const handleSubmit = async () => {
    if (!prompt.trim() || isStreaming) return

    setError(null)
    clearStream()
    setStreaming(true)

    const controller = new AbortController()
    let runId: string | null = null

    try {
      await streamDesignRequest(
        'submit',
        {
          conversation_id: conversationId,
          prompt: prompt.trim(),
          options: {
            include_diagrams: includeDiagrams,
            include_scaling: includeScaling,
            diagram_style: 'flowchart',
          },
        },
        (event, data) => {
          if (event === 'run_started' && data && typeof data === 'object' && 'run_id' in data) {
            runId = String((data as { run_id: string }).run_id)
            setActiveRun(runId)
          } else if (event === 'run_error') {
            const err = data && typeof data === 'object' && 'error' in data ? String((data as { error: string }).error) : 'Design run failed'
            setError(err)
          } else {
            appendStreamContent(`${JSON.stringify(data, null, 2)}\n\n`)
          }
        },
        controller.signal
      )

      if (runId) {
        onComplete(runId)
        setPrompt('')
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to submit design')
    } finally {
      setStreaming(false)
    }
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Sparkles className="h-5 w-5 text-primary" />
          Design prompt
        </CardTitle>
        <CardDescription>Describe the system you want Architect AI to design</CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        {examples.length > 0 && (
          <div className="flex flex-wrap gap-2">
            {examples.map((example) => (
              <Button
                key={example.title}
                variant="outline"
                size="sm"
                onClick={() => setPrompt(example.prompt)}
              >
                {example.title}
              </Button>
            ))}
          </div>
        )}

        <Textarea
          placeholder="Design a scalable real-time chat system with WebSockets, message queues, and horizontal scaling..."
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          rows={5}
          disabled={isStreaming}
        />

        <div className="flex flex-wrap gap-6">
          <div className="flex items-center gap-2">
            <Switch id="diagrams" checked={includeDiagrams} onCheckedChange={setIncludeDiagrams} />
            <Label htmlFor="diagrams">Include diagrams</Label>
          </div>
          <div className="flex items-center gap-2">
            <Switch id="scaling" checked={includeScaling} onCheckedChange={setIncludeScaling} />
            <Label htmlFor="scaling">Include scaling analysis</Label>
          </div>
        </div>

        {error && <p className="text-sm text-destructive">{error}</p>}

        <Button onClick={handleSubmit} disabled={!prompt.trim() || isStreaming} className="w-full sm:w-auto">
          {isStreaming ? (
            <>
              <Loader2 className="animate-spin" />
              Generating design...
            </>
          ) : (
            'Submit design'
          )}
        </Button>

        {designRequestId && (
          <p className="text-xs text-muted-foreground">
            Active design request: {designRequestId.slice(0, 8)}...
          </p>
        )}

        <input type="hidden" value={threadId} readOnly />
      </CardContent>
    </Card>
  )
}
