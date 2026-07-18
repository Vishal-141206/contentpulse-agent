import { useState, useEffect } from 'react'
import { endpoints } from '../services/api'

export const useAnalysis = () => {
  const [dashboard, setDashboard] = useState(null)
  const [segments, setSegments] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const fetchDashboard = async () => {
    try {
      setLoading(true)
      setError(null)
      const response = await endpoints.getDashboard()
      setDashboard(response.data)
    } catch (err) {
      setError(err.message || 'Failed to fetch dashboard')
      console.error('Dashboard error:', err)
    } finally {
      setLoading(false)
    }
  }

  const fetchSegments = async () => {
    try {
      setLoading(true)
      setError(null)
      const response = await endpoints.getSegments()
      setSegments(response.data)
    } catch (err) {
      setError(err.message || 'Failed to fetch segments')
      console.error('Segments error:', err)
    } finally {
      setLoading(false)
    }
  }

  return {
    dashboard,
    segments,
    loading,
    error,
    fetchDashboard,
    fetchSegments,
  }
}

export default useAnalysis
