import React, { useState } from 'react'
import { endpoints } from '../services/api'
import Header from '../components/Header'
import { Spinner } from '../components/LoadingAnimation'
import { Download, FileJson, FileText } from 'lucide-react'

export const Report = () => {
  const [report, setReport] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const generateReport = async () => {
    try {
      setLoading(true)
      setError(null)
      const response = await endpoints.generateReport()
      setReport(response.data.report)
    } catch (err) {
      setError(err.message || 'Failed to generate report')
    } finally {
      setLoading(false)
    }
  }

  const exportJson = async () => {
    try {
      const response = await endpoints.exportReportJson()
      const dataStr = JSON.stringify(response.data.report, null, 2)
      const dataBlob = new Blob([dataStr], { type: 'application/json' })
      const url = URL.createObjectURL(dataBlob)
      const link = document.createElement('a')
      link.href = url
      link.download = `contentpulse-report-${new Date().toISOString().split('T')[0]}.json`
      link.click()
    } catch (err) {
      alert('Failed to export JSON')
    }
  }

  const exportHtml = async () => {
    try {
      const response = await endpoints.exportReportHtml()
      const dataBlob = new Blob([response.data.html], { type: 'text/html' })
      const url = URL.createObjectURL(dataBlob)
      const link = document.createElement('a')
      link.href = url
      link.download = `contentpulse-report-${new Date().toISOString().split('T')[0]}.html`
      link.click()
    } catch (err) {
      alert('Failed to export HTML')
    }
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <Header />

      <main className="max-w-4xl mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Editorial Strategy Report</h1>
          <p className="text-gray-600">Comprehensive analysis with actionable recommendations</p>
        </div>

        {!report ? (
          <div className="bg-white rounded-lg border border-gray-200 p-8 text-center">
            <button
              onClick={generateReport}
              disabled={loading}
              className="bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold px-6 py-3 rounded-lg flex items-center gap-2 mx-auto"
            >
              {loading ? (
                <>
                  <Spinner size="sm" color="white" />
                  Generating...
                </>
              ) : (
                'Generate Report'
              )}
            </button>
          </div>
        ) : (
          <>
            {/* Export Options */}
            <div className="flex gap-4 mb-8">
              <button
                onClick={exportJson}
                className="flex items-center gap-2 bg-blue-600 hover:bg-blue-700 text-white font-semibold px-4 py-2 rounded-lg"
              >
                <FileJson className="w-4 h-4" />
                Export JSON
              </button>
              <button
                onClick={exportHtml}
                className="flex items-center gap-2 bg-blue-600 hover:bg-blue-700 text-white font-semibold px-4 py-2 rounded-lg"
              >
                <FileText className="w-4 h-4" />
                Export HTML
              </button>
            </div>

            {/* Executive Summary */}
            <div className="bg-white rounded-lg border border-gray-200 p-6 mb-8">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Executive Summary</h2>
              <pre className="text-sm text-gray-700 whitespace-pre-wrap font-sans">
                {report.executive_summary}
              </pre>
            </div>

            {/* Performance Highlights */}
            {report.performance_highlights && (
              <div className="bg-white rounded-lg border border-gray-200 p-6 mb-8">
                <h2 className="text-2xl font-bold text-gray-900 mb-4">
                  🏆 {report.performance_highlights.title}
                </h2>
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead className="bg-gray-50">
                      <tr>
                        <th className="px-6 py-3 text-left font-semibold">Rank</th>
                        <th className="px-6 py-3 text-left font-semibold">Title</th>
                        <th className="px-6 py-3 text-left font-semibold">Topic</th>
                        <th className="px-6 py-3 text-left font-semibold">Views</th>
                        <th className="px-6 py-3 text-left font-semibold">Engagement</th>
                      </tr>
                    </thead>
                    <tbody>
                      {report.performance_highlights.articles.map((article, idx) => (
                        <tr key={idx} className="border-b border-gray-200 hover:bg-gray-50">
                          <td className="px-6 py-4">{article.rank}</td>
                          <td className="px-6 py-4">{article.title}</td>
                          <td className="px-6 py-4">{article.topic}</td>
                          <td className="px-6 py-4">{article.views?.toLocaleString()}</td>
                          <td className="px-6 py-4">{article.engagement_rate}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Key Risks */}
            {report.key_risks && (
              <div className="bg-white rounded-lg border border-red-200 p-6 mb-8">
                <h2 className="text-2xl font-bold text-red-900 mb-4">
                  ⚠️ {report.key_risks.title}
                </h2>
                <p className="text-gray-700 mb-4">{report.key_risks.key_insight}</p>
                <div className="space-y-3">
                  {report.key_risks.bottom_performers?.map((item, idx) => (
                    <div key={idx} className="p-4 bg-red-50 rounded border border-red-100">
                      <p className="font-semibold text-red-900">{item.title}</p>
                      <p className="text-sm text-red-700">Views: {item.views?.toLocaleString()} | Action: {item.action}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Action Recommendations */}
            {report.action_recommendations && (
              <div className="bg-white rounded-lg border border-gray-200 p-6 mb-8">
                <h2 className="text-2xl font-bold text-gray-900 mb-4">
                  📋 Editorial Action Plan
                </h2>
                <div className="space-y-4">
                  {['continue', 'stop', 'refresh', 'create'].map((action) => {
                    const actionData = report.action_recommendations[action]
                    if (!actionData) return null
                    return (
                      <div key={action} className="p-4 bg-blue-50 rounded border border-blue-200">
                        <h3 className="font-semibold text-blue-900 capitalize mb-2">{action}</h3>
                        <p className="text-sm text-blue-700 mb-2">{actionData.description}</p>
                        <p className="text-sm font-semibold text-gray-700">Count: {actionData.count}</p>
                      </div>
                    )
                  })}
                </div>
              </div>
            )}
          </>
        )}

        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-6 text-red-700">
            {error}
          </div>
        )}
      </main>
    </div>
  )
}

export default Report
