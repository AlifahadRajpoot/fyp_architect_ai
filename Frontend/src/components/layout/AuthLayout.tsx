import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Layers } from 'lucide-react'
import { ThemeToggle } from '@/components/theme/ThemeToggle'

export function AuthLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="relative min-h-screen gradient-mesh">
      <div className="absolute right-4 top-4">
        <ThemeToggle />
      </div>

      <div className="flex min-h-screen items-center justify-center px-4 py-12">
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.4 }}
          className="w-full max-w-md"
        >
          <div className="mb-8 text-center">
            <Link to="/" className="inline-flex items-center gap-3">
              <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-primary text-primary-foreground shadow-lg">
                <Layers className="h-6 w-6" />
              </div>
              <div className="text-left">
                <h1 className="text-2xl font-bold tracking-tight">Architect AI</h1>
                <p className="text-sm text-muted-foreground">AI-powered system design</p>
              </div>
            </Link>
          </div>
          {children}
        </motion.div>
      </div>
    </div>
  )
}
