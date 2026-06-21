import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { Download, FileDown, Loader2 } from 'lucide-react'
import { downloadExport, exportMarkdown, exportPdf } from '@/api/exports'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Checkbox } from '@/components/ui/checkbox'
import { Label } from '@/components/ui/label'
import { EXPORT_SECTIONS } from '@/lib/config'

interface ExportPanelProps {
  runId: string | null
}

export function ExportPanel({ runId }: ExportPanelProps) {
  const [selectedSections, setSelectedSections] = useState<string[]>(
    EXPORT_SECTIONS.map((s) => s.id)
  )
  const [lastExportId, setLastExportId] = useState<string | null>(null)

  const toggleSection = (id: string) => {
    setSelectedSections((prev) =>
      prev.includes(id) ? prev.filter((s) => s !== id) : [...prev, id]
    )
  }

  const pdfMutation = useMutation({
    mutationFn: () => exportPdf(runId!, selectedSections),
    onSuccess: (data) => setLastExportId(data.export_id),
  })

  const mdMutation = useMutation({
    mutationFn: () => exportMarkdown(runId!, selectedSections),
    onSuccess: (data) => setLastExportId(data.export_id),
  })

  const downloadMutation = useMutation({
    mutationFn: (exportId: string) => downloadExport(exportId),
  })

  if (!runId) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Export</CardTitle>
          <CardDescription>Export your design artifacts after a run completes</CardDescription>
        </CardHeader>
      </Card>
    )
  }

  const isPending = pdfMutation.isPending || mdMutation.isPending

  return (
    <Card>
      <CardHeader>
        <CardTitle>Export design</CardTitle>
        <CardDescription>Download your architecture as PDF or Markdown</CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="grid gap-3 sm:grid-cols-2">
          {EXPORT_SECTIONS.map((section) => (
            <div key={section.id} className="flex items-center gap-2">
              <Checkbox
                id={section.id}
                checked={selectedSections.includes(section.id)}
                onCheckedChange={() => toggleSection(section.id)}
              />
              <Label htmlFor={section.id} className="cursor-pointer">
                {section.label}
              </Label>
            </div>
          ))}
        </div>

        <div className="flex flex-wrap gap-2">
          <Button
            variant="outline"
            disabled={selectedSections.length === 0 || isPending}
            onClick={() => pdfMutation.mutate()}
          >
            {pdfMutation.isPending ? (
              <Loader2 className="animate-spin" />
            ) : (
              <FileDown className="h-4 w-4" />
            )}
            Export PDF
          </Button>
          <Button
            variant="outline"
            disabled={selectedSections.length === 0 || isPending}
            onClick={() => mdMutation.mutate()}
          >
            {mdMutation.isPending ? (
              <Loader2 className="animate-spin" />
            ) : (
              <Download className="h-4 w-4" />
            )}
            Export Markdown
          </Button>
          {lastExportId && (
            <Button
              variant="secondary"
              disabled={downloadMutation.isPending}
              onClick={() => downloadMutation.mutate(lastExportId)}
            >
              {downloadMutation.isPending ? (
                <Loader2 className="animate-spin" />
              ) : (
                <Download className="h-4 w-4" />
              )}
              Download latest
            </Button>
          )}
        </div>
      </CardContent>
    </Card>
  )
}
