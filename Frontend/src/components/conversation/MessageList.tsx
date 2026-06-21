import { useMemo } from 'react'
import { ScrollArea } from '@/components/ui/scroll-area'
import { cn, formatDate } from '@/lib/utils'
import type { Message } from '@/types'

interface MessageListProps {
  messages: Message[]
  streamingContent?: string
  isStreaming?: boolean
}

export function MessageList({ messages, streamingContent, isStreaming }: MessageListProps) {
  const sorted = useMemo(
    () => [...messages].sort((a, b) => new Date(a.created_at).getTime() - new Date(b.created_at).getTime()),
    [messages]
  )

  return (
    <ScrollArea className="h-[420px] rounded-xl border bg-card/50 p-4">
      <div className="space-y-4">
        {sorted.length === 0 && !isStreaming && (
          <p className="py-8 text-center text-sm text-muted-foreground">
            No messages yet. Submit a design prompt to begin.
          </p>
        )}

        {sorted.map((message) => (
          <div
            key={message.id}
            className={cn(
              'rounded-xl px-4 py-3 text-sm',
              message.role === 'user'
                ? 'ml-8 bg-primary text-primary-foreground'
                : 'mr-8 border bg-background'
            )}
          >
            <div className="mb-1 flex items-center justify-between gap-2 text-xs opacity-70">
              <span className="capitalize">{message.role}</span>
              <span>{formatDate(message.created_at)}</span>
            </div>
            <pre className="whitespace-pre-wrap break-words font-sans">{message.content}</pre>
          </div>
        ))}

        {isStreaming && streamingContent && (
          <div className="mr-8 rounded-xl border bg-background px-4 py-3 text-sm">
            <div className="mb-1 text-xs opacity-70">assistant · streaming</div>
            <pre className="whitespace-pre-wrap break-words font-sans">{streamingContent}</pre>
          </div>
        )}
      </div>
    </ScrollArea>
  )
}
