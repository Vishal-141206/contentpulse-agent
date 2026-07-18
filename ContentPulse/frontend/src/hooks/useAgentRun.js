import { useState } from 'react'
import { endpoints } from '../services/api'

export const useAgentRun = () => {
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [progress, setProgress] = useState(0)

  const runAgent = async () => {
    try {
      setLoading(true)
      setError(null)
      setProgress(0)

      // Simulate progress
      const progressInterval = setInterval(() => {
        setProgress(prev => Math.min(prev + 10, 90))
      }, 200)

      const response = await endpoints.agentRun()
      clearInterval(progressInterval)
      setProgress(100)

      setResult(response.data)
    } catch (err) {
      setError(err.message || 'Failed to run agent')
      console.error('Agent error:', err)
    } finally {
      setLoading(false)
    }
  }

  const reset = () => {
    setResult(null)
    setError(null)
    setProgress(0)
  }

  return {
    result,
    loading,
    error,
    progress,
    runAgent,
    reset,
  }
}

export default useAgentRun
