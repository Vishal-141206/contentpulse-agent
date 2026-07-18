import React, { useEffect } from 'react'
import { useAnalysis } from '../hooks/useAnalysis'
import Header from '../components/Header'
import MetricsCard from '../components/MetricsCard'
import ContentTable from '../components/ContentTable'
import PerformanceChart from '../components/PerformanceChart'
import { LoadingAnimation, Spinner } from '../components/LoadingAnimation'
import { TrendingUp, Users, BarChart3, Target } from 'lucide-react'

export const Dashboard = () => {
  const { dashboard, loading, error, fetchDashboard } = useAnalysis()

  useEffect(() => {
    fetchDashboard()
  }, [])

  if (error) {
    return (
      <div className="min-h-screen bg-gray-100">
        <Header />
        <div className="max-w-7xl mx-auto px-4 py-8">
          <div className="bg-red-50 border border-red-200 rounded-lg p-6">
            <h2 className="text-red-800 font-semibold">Error</h2>
            <p className="text-red-700">{error}</p>
          </div>
        </div>
      </div>
    )
  }

  if (loading || !dashboard) {
    return (
      <div className="min-h-screen bg-gray-100">
        <Header />
        <div className="max-w-7xl mx-auto px-4 py-8">
          <LoadingAnimation />
        </div>
      </div>
    )
  }

  const topPerformers = dashboard.top_performers || []
  const bottomPerformers = dashboard.bottom_performers || []
  const metrics = dashboard.key_metrics || {}

  const topPerformerColumns = [
    { key: 'title', label: 'Title' },
    { key: 'topic', label: 'Topic' },
    { key: 'format', label: 'Format' },
    { key: 'views', label: 'Views', render: (v) => v?.toLocaleString() },
    { key: 'engagement_rate', label: 'Engagement', render: (v) => `${(v * 100).toFixed(2)}%` },
    { key: 'conversions', label: 'Conversions', render: (v) => v?.toLocaleString() },
  ]

  return (
    <div className="min-h-screen bg-gray-100">
      <Header />

      <main className="max-w-7xl mx-auto px-4 py-8">
        {/* Hero Section */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Editorial Dashboard</h1>
          <p className="text-gray-600">Real-time content performance insights powered by AI</p>
        </div>

        {/* Key Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <MetricsCard
            title="Total Articles"
            value={dashboard.overview?.total_articles}
            icon={BarChart3}
            color="blue"
          />
          <MetricsCard
            title="Average Views"
            value={Math.round(metrics.avg_views)}
            icon={TrendingUp}
            color="green"
          />
          <MetricsCard
            title="Avg Engagement"
            value={(metrics.avg_engagement_rate * 100).toFixed(2)}
            unit="%"
            icon={Users}
            color="purple"
          />
          <MetricsCard
            title="Total Conversions"
            value={Math.round(metrics.avg_conversions)}
            icon={Target}
            color="blue"
          />
        </div>

        {/* Top Performers */}
        <div className="bg-white rounded-lg border border-gray-200 p-6 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">🏆 Top Performers</h2>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-gray-50">
                <tr>
                  {topPerformerColumns.map((col) => (
                    <th key={col.key} className="px-6 py-3 text-left font-semibold text-gray-700">
                      {col.label}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {topPerformers.slice(0, 5).map((item, idx) => (
                  <tr key={idx} className="border-b border-gray-200 hover:bg-gray-50">
                    {topPerformerColumns.map((col) => (
                      <td key={col.key} className="px-6 py-4 text-gray-900">
                        {col.render ? col.render(item[col.key]) : item[col.key]}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Bottom Performers */}
        <div className="bg-white rounded-lg border border-gray-200 p-6">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">⚠️ Underperformers</h2>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-gray-50">
                <tr>
                  {topPerformerColumns.map((col) => (
                    <th key={col.key} className="px-6 py-3 text-left font-semibold text-gray-700">
                      {col.label}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {bottomPerformers.slice(0, 5).map((item, idx) => (
                  <tr key={idx} className="border-b border-gray-200 hover:bg-red-50">
                    {topPerformerColumns.map((col) => (
                      <td key={col.key} className="px-6 py-4 text-gray-900">
                        {col.render ? col.render(item[col.key]) : item[col.key]}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </main>
    </div>
  )
}

export default Dashboard
