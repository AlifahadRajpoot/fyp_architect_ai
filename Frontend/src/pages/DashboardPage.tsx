import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { motion } from 'framer-motion'
import { Loader2, MessageSquarePlus, Plus, Trash2 } from 'lucide-react'
import { createConversation, deleteConversation, getAllConversations } from '@/api/conversations'
import { getMe } from '@/api/auth'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { formatDate } from '@/lib/utils'
import { useAuthStore } from '@/stores/authStore'
import type { Conversation } from '@/types'

export default function DashboardPage() {
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const setUser = useAuthStore((s) => s.setUser)
  const user = useAuthStore((s) => s.user)
  const [newTitle, setNewTitle] = useState('')

  useQuery({
    queryKey: ['me'],
    queryFn: async () => {
      const me = await getMe()
      setUser(me)
      return me
    },
  })

  const { data: conversations = [], isLoading } = useQuery({
    queryKey: ['conversations'],
    queryFn: getAllConversations,
  })

  const createMutation = useMutation({
    mutationFn: (title: string) => createConversation(title),
    onSuccess: (conversation) => {
      queryClient.invalidateQueries({ queryKey: ['conversations'] })
      setNewTitle('')
      navigate(`/conversations/${conversation.id}`)
    },
  })

  const deleteMutation = useMutation({
    mutationFn: (id: string) => deleteConversation(id),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['conversations'] }),
  })

  const handleCreate = () => {
    const title = newTitle.trim() || 'New Design Session'
    createMutation.mutate(title)
  }

  return (
    <div className="space-y-8">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">
            Welcome back{user?.username ? `, ${user.username}` : ''}
          </h1>
          <p className="mt-1 text-muted-foreground">
            Create a new design session or continue an existing architecture conversation.
          </p>
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <MessageSquarePlus className="h-5 w-5" />
            New design session
          </CardTitle>
          <CardDescription>Start a fresh system design with AI agents</CardDescription>
        </CardHeader>
        <CardContent className="flex flex-col gap-3 sm:flex-row">
          <Input
            placeholder="E.g. Microservices e-commerce platform"
            value={newTitle}
            onChange={(e) => setNewTitle(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleCreate()}
          />
          <Button onClick={handleCreate} disabled={createMutation.isPending} className="shrink-0">
            {createMutation.isPending ? (
              <Loader2 className="animate-spin" />
            ) : (
              <Plus className="h-4 w-4" />
            )}
            Create session
          </Button>
        </CardContent>
      </Card>

      <div>
        <h2 className="mb-4 text-lg font-semibold">Your sessions</h2>

        {isLoading ? (
          <div className="flex items-center justify-center py-16">
            <Loader2 className="h-8 w-8 animate-spin text-muted-foreground" />
          </div>
        ) : conversations.length === 0 ? (
          <Card className="border-dashed">
            <CardContent className="flex flex-col items-center justify-center py-16 text-center">
              <MessageSquarePlus className="mb-4 h-12 w-12 text-muted-foreground/50" />
              <p className="font-medium">No design sessions yet</p>
              <p className="mt-1 text-sm text-muted-foreground">
                Create your first session to start architecting systems with AI.
              </p>
            </CardContent>
          </Card>
        ) : (
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {conversations.map((conversation: Conversation, index) => (
              <motion.div
                key={conversation.id}
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.05 }}
              >
                <Card
                  className="group cursor-pointer transition-all hover:border-primary/40 hover:shadow-md"
                  onClick={() => navigate(`/conversations/${conversation.id}`)}
                >
                  <CardHeader className="pb-3">
                    <div className="flex items-start justify-between gap-2">
                      <CardTitle className="line-clamp-2 text-base">{conversation.title}</CardTitle>
                      <Button
                        variant="ghost"
                        size="icon"
                        className="h-8 w-8 shrink-0 opacity-0 transition-opacity group-hover:opacity-100"
                        onClick={(e) => {
                          e.stopPropagation()
                          deleteMutation.mutate(conversation.id)
                        }}
                      >
                        <Trash2 className="h-4 w-4 text-destructive" />
                      </Button>
                    </div>
                    <CardDescription>{formatDate(conversation.updated_at ?? conversation.created_at)}</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <p className="line-clamp-2 text-sm text-muted-foreground">
                      {conversation.last_message_preview || 'No messages yet'}
                    </p>
                    {conversation.message_count != null && (
                      <p className="mt-2 text-xs text-muted-foreground">
                        {conversation.message_count} message{conversation.message_count !== 1 ? 's' : ''}
                      </p>
                    )}
                  </CardContent>
                </Card>
              </motion.div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
