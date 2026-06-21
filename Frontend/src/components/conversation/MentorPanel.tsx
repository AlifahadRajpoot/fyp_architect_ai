import { useState } from 'react'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { Loader2, Send } from 'lucide-react'
import { streamMentorQuestion } from '@/api/design'
import { getMentorHistory } from '@/api/runs'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { ScrollArea } from '@/components/ui/scroll-area'
import { Textarea } from '@/components/ui/textarea'
import { formatDate } from '@/lib/utils'

interface MentorPanelProps {
  runId: string | null
  threadId: string
}

export function MentorPanel({ runId, threadId }: MentorPanelProps) {
  const queryClient = useQueryClient()
  const [question, setQuestion] = useState('')
  const [streamingAnswer, setStreamingAnswer] = useState('')
  const [isAsking, setIsAsking] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const { data: historyData } = useQuery({
    queryKey: ['mentor-history', runId],
    queryFn: () => getMentorHistory(runId!),
    enabled: !!runId,
  })

  const askMutation = useMutation({
    mutationFn: async (q: string) => {
      if (!runId) throw new Error('No active run')
      setStreamingAnswer('')
      setIsAsking(true)
      setError(null)

      await streamMentorQuestion(
        { run_id: runId, thread_id: threadId, question: q },
        (event, data) => {
          if (event === 'mentor_chunk' && data && typeof data === 'object' && 'chunk' in data) {
            setStreamingAnswer((prev) => prev + String((data as { chunk: string }).chunk))
          } else if (event === 'mentor_error') {
            const err = data && typeof data === 'object' && 'error' in data ? String((data as { error: string }).error) : 'Mentor error'
            setError(err)
          }
        }
      )
    },
    onSuccess: () => {
      setQuestion('')
      queryClient.invalidateQueries({ queryKey: ['mentor-history', runId] })
    },
    onSettled: () => setIsAsking(false),
  })

  if (!runId) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>AI Mentor</CardTitle>
          <CardDescription>Ask questions about your design after a run completes</CardDescription>
        </CardHeader>
      </Card>
    )
  }

  const history = historyData?.history ?? []

  return (
    <Card>
      <CardHeader>
        <CardTitle>AI Mentor</CardTitle>
        <CardDescription>Get expert guidance on your system design</CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <ScrollArea className="h-[280px] rounded-lg border p-4">
          <div className="space-y-4">
            {history.length === 0 && !streamingAnswer && (
              <p className="text-center text-sm text-muted-foreground">No mentor questions yet</p>
            )}
            {[...history].reverse().map((item) => (
              <div key={item.id} className="space-y-2">
                <div className="rounded-lg bg-primary/10 px-3 py-2 text-sm">
                  <p className="text-xs text-muted-foreground">{formatDate(item.created_at)}</p>
                  <p className="font-medium">Q: {item.question}</p>
                </div>
                <div className="rounded-lg border px-3 py-2 text-sm">
                  <p>{item.answer}</p>
                </div>
              </div>
            ))}
            {streamingAnswer && (
              <div className="rounded-lg border px-3 py-2 text-sm">
                <p className="mb-1 text-xs text-muted-foreground">Answering...</p>
                <p>{streamingAnswer}</p>
              </div>
            )}
          </div>
        </ScrollArea>

        <div className="flex gap-2">
          <Textarea
            placeholder="Why did you choose this database architecture?"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            rows={2}
            disabled={isAsking}
          />
          <Button
            size="icon"
            className="shrink-0 self-end"
            disabled={!question.trim() || isAsking}
            onClick={() => askMutation.mutate(question.trim())}
          >
            {isAsking ? <Loader2 className="animate-spin" /> : <Send className="h-4 w-4" />}
          </Button>
        </div>

        {error && <p className="text-sm text-destructive">{error}</p>}
      </CardContent>
    </Card>
  )
}
