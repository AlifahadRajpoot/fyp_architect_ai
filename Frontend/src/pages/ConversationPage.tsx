import { useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { ArrowLeft, Loader2 } from 'lucide-react'
import { getConversation, getMessages } from '@/api/conversations'
import { getRun } from '@/api/runs'
import { ArtifactsPanel } from '@/components/conversation/ArtifactsPanel'
import { DesignPromptPanel } from '@/components/conversation/DesignPromptPanel'
import { ExportPanel } from '@/components/conversation/ExportPanel'
import { MentorPanel } from '@/components/conversation/MentorPanel'
import { MessageList } from '@/components/conversation/MessageList'
import { RunStatusPanel } from '@/components/conversation/RunStatusPanel'
import { Button } from '@/components/ui/button'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { useDesignStore } from '@/stores/authStore'

export default function ConversationPage() {
  const { id } = useParams<{ id: string }>()
  const queryClient = useQueryClient()
  const [activeRunId, setActiveRunId] = useState<string | null>(null)

  const { streamingContent, isStreaming } = useDesignStore()

  const { data: conversation, isLoading: loadingConversation } = useQuery({
    queryKey: ['conversation', id],
    queryFn: () => getConversation(id!),
    enabled: !!id,
  })

  const { data: messages = [], refetch: refetchMessages } = useQuery({
    queryKey: ['messages', id],
    queryFn: () => getMessages(id!),
    enabled: !!id,
  })

  const { data: activeRun } = useQuery({
    queryKey: ['run', activeRunId],
    queryFn: () => getRun(activeRunId!),
    enabled: !!activeRunId,
  })

  const handleDesignComplete = (runId: string) => {
    setActiveRunId(runId)
    refetchMessages()
    queryClient.invalidateQueries({ queryKey: ['artifacts', runId] })
    queryClient.invalidateQueries({ queryKey: ['run-status', runId] })
  }

  if (loadingConversation) {
    return (
      <div className="flex items-center justify-center py-24">
        <Loader2 className="h-8 w-8 animate-spin text-muted-foreground" />
      </div>
    )
  }

  if (!conversation || !id) {
    return (
      <div className="py-16 text-center">
        <p className="text-muted-foreground">Conversation not found</p>
        <Button asChild className="mt-4">
          <Link to="/dashboard">Back to dashboard</Link>
        </Button>
      </div>
    )
  }

  const designRequestId = activeRun?.design_request_id ?? null

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-4">
        <Button variant="ghost" size="icon" asChild>
          <Link to="/dashboard">
            <ArrowLeft className="h-5 w-5" />
          </Link>
        </Button>
        <div>
          <h1 className="text-2xl font-bold tracking-tight">{conversation.title}</h1>
          <p className="text-sm text-muted-foreground">Design workspace</p>
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-3">
        <div className="space-y-6 lg:col-span-2">
          <DesignPromptPanel
            conversationId={id}
            threadId={conversation.thread_id}
            designRequestId={designRequestId}
            onComplete={handleDesignComplete}
          />

          <div>
            <h2 className="mb-3 text-lg font-semibold">Conversation</h2>
            <MessageList
              messages={messages}
              streamingContent={streamingContent}
              isStreaming={isStreaming}
            />
          </div>
        </div>

        <div className="space-y-6">
          <RunStatusPanel runId={activeRunId} />
        </div>
      </div>

      <Tabs defaultValue="artifacts" className="w-full">
        <TabsList>
          <TabsTrigger value="artifacts">Artifacts</TabsTrigger>
          <TabsTrigger value="mentor">Mentor</TabsTrigger>
          <TabsTrigger value="export">Export</TabsTrigger>
        </TabsList>
        <TabsContent value="artifacts">
          <ArtifactsPanel runId={activeRunId} />
        </TabsContent>
        <TabsContent value="mentor">
          <MentorPanel runId={activeRunId} threadId={conversation.thread_id} />
        </TabsContent>
        <TabsContent value="export">
          <ExportPanel runId={activeRunId} />
        </TabsContent>
      </Tabs>
    </div>
  )
}
