import { useQuery } from '@tanstack/react-query'
import { getRunStatus } from '@/api/runs'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Progress } from '@/components/ui/progress'

interface RunStatusPanelProps {
  runId: string | null
}

export function RunStatusPanel({ runId }: RunStatusPanelProps) {
  const { data: status } = useQuery({
    queryKey: ['run-status', runId],
    queryFn: () => getRunStatus(runId!),
    enabled: !!runId,
    refetchInterval: (query) => {
      const data = query.state.data
      if (!data) return 2000
      return data.status === 'completed' || data.status === 'failed' ? false : 2000
    },
  })

  if (!runId) return null

  const percentage = status?.progress?.percentage ?? 0

  return (
    <Card>
      <CardHeader className="pb-3">
        <CardTitle className="text-base">Run status</CardTitle>
      </CardHeader>
      <CardContent className="space-y-3">
        <div className="flex items-center justify-between text-sm">
          <span className="capitalize text-muted-foreground">{status?.status ?? 'pending'}</span>
          <span className="font-medium">{percentage}%</span>
        </div>
        <Progress value={percentage} />
        {status?.progress?.current_node && (
          <p className="text-xs text-muted-foreground">
            Current: {status.progress.current_node}
          </p>
        )}
        {status?.error && (
          <p className="text-xs text-destructive">{status.error}</p>
        )}
      </CardContent>
    </Card>
  )
}
