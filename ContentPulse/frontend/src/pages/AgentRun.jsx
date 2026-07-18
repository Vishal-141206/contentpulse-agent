import React from 'react'
import { useAgentRun } from '../hooks/useAgentRun'
import Header from '../components/Header'
import { Spinner } from '../components/LoadingAnimation'
import { CheckCircle, Circle } from 'lucide-react'

export const AgentRun = () => {
  const { result, loading, error, progress, runAgent, reset } = useAgentRun()

  const phases = [
    { name: 'OBSERVE', description: 'Load and analyze dataset' },
    { name: 'ANALYZE', description: 'Compute metrics and patterns' },
    { name: 'REASON', description: 'Apply AI reasoning' },
    { name: 'PLAN', description: 'Generate action plan' },
    { name: 'ACT', description: 'Create recommendations' },
  ]

  const getPhaseProgress = (index) => {
    const phaseSize = 100 / phases.length
    const phaseProgress = (progress - index * phaseSize) / phaseSize
    return Math.max(0, Math.min(100, phaseProgress))
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <Header />

      <main className="max-w-6xl mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">AI Agent Workflow</h1>
          <p className="text-gray-600">Full autonomous editorial intelligence pipeline</p>
        </div>

        {!result ? (
          <div className="bg-white rounded-lg border border-gray-200 p-8">
            <button
              onClick={runAgent}
              disabled={loading}
              className="bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold px-8 py-4 rounded-lg flex items-center gap-2 mx-auto text-lg"
            >
              {loading ? (
                <>
                  <Spinner size="sm" color="white" />
                  Running Agent...
                </>
              ) : (
                '🚀 Run Agent'
              )}
            </button>

            {loading && (
              <div className="mt-8 space-y-6">
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-blue-600 h-2 rounded-full transition-all duration-300"
                    style={{ width: `${progress}%` }}
                  />
                </div>

                <div className="space-y-4">
                  {phases.map((phase, idx) => {
                    const phaseProgress = getPhaseProgress(idx)
                    const isActive = phaseProgress > 0 && phaseProgress < 100
                    const isComplete = phaseProgress >= 100

                    return (
                      <div key={idx} className="flex gap-4 items-start">
                        <div className="mt-1">
                          {isComplete ? (
                            <CheckCircle className="w-6 h-6 text-green-600" />
                          ) : (
                            <Circle className={`w-6 h-6 ${isActive ? 'text-blue-600' : 'text-gray-300'}`} />
                          )}
                        </div>
                        <div className="flex-1">
                          <div className="flex justify-between mb-1">
                            <h3 className={`font-semibold ${isActive || isComplete ? 'text-gray-900' : 'text-gray-500'}`}>
                              {phase.name}
                            </h3>
                            <span className="text-sm text-gray-500">
                              {isComplete ? '100%' : `${Math.round(phaseProgress)}%`}
                            </span>
                          </div>
                          <p className="text-sm text-gray-600 mb-2">{phase.description}</p>
                          <div className="w-full bg-gray-200 rounded-full h-1.5">
                            <div
                              className="bg-blue-600 h-1.5 rounded-full transition-all duration-300"
                              style={{ width: `${phaseProgress}%` }}
                            />
                          </div>
                        </div>
                      </div>
                    )
                  })}
                </div>
              </div>
            )}
          </div>
        ) : (
          <>
            <button
              onClick={reset}
              className="mb-8 text-blue-600 hover:text-blue-700 font-semibold"
            >
              ← Run Agent Again
            </button>

            {/* Workflow Results */}
            <div className="space-y-8">
              {/* Observations */}
              {result.observations && (
                <div className="bg-white rounded-lg border border-gray-200 p-6">
                  <h2 className="text-2xl font-bold text-gray-900 mb-4">👁️ Observations</h2>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div className="p-4 bg-blue-50 rounded">
                      <p className="text-sm text-gray-600">Total Articles</p>
                      <p className="text-3xl font-bold text-blue-600">{result.observations.total_articles}</p>
                    </div>
                    <div className="p-4 bg-purple-50 rounded">
                      <p className="text-sm text-gray-600">Topics Analyzed</p>
                      <p className="text-3xl font-bold text-purple-600">{result.observations.topics?.length}</p>
                    </div>
                    <div className="p-4 bg-green-50 rounded">
                      <p className="text-sm text-gray-600">Content Formats</p>
                      <p className="text-3xl font-bold text-green-600">{result.observations.formats?.length}</p>
                    </div>
                    <div className="p-4 bg-orange-50 rounded">
                      <p className="text-sm text-gray-600">Distribution Channels</p>
                      <p className="text-3xl font-bold text-orange-600">{result.observations.channels?.length}</p>
                    </div>
                  </div>
                </div>
              )}

              {/* Analysis */}
              {result.analysis && (
                <div className="bg-white rounded-lg border border-gray-200 p-6">
                  <h2 className="text-2xl font-bold text-gray-900 mb-4">📊 Analysis</h2>
                  <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                    <div className="p-4 bg-green-50 rounded border border-green-200">
                      <p className="text-sm text-gray-600">Top Performers</p>
                      <p className="text-3xl font-bold text-green-600">{result.analysis.top_performers_count}</p>
                    </div>
                    <div className="p-4 bg-red-50 rounded border border-red-200">
                      <p className="text-sm text-gray-600">Underperformers</p>
                      <p className="text-3xl font-bold text-red-600">{result.analysis.bottom_performers_count}</p>
                    </div>
                    <div className="p-4 bg-yellow-50 rounded border border-yellow-200">
                      <p className="text-sm text-gray-600">Hidden Gems</p>
                      <p className="text-3xl font-bold text-yellow-600">{result.analysis.hidden_gems_count}</p>
                    </div>
                    <div className="p-4 bg-orange-50 rounded border border-orange-200">
                      <p className="text-sm text-gray-600">Declining Content</p>
                      <p className="text-3xl font-bold text-orange-600">{result.analysis.declining_content_count}</p>
                    </div>
                    <div className="p-4 bg-blue-50 rounded border border-blue-200">
                      <p className="text-sm text-gray-600">Search Opportunities</p>
                      <p className="text-3xl font-bold text-blue-600">{result.analysis.search_opportunities_count}</p>
                    </div>
                    <div className="p-4 bg-purple-50 rounded border border-purple-200">
                      <p className="text-sm text-gray-600">Content Gaps</p>
                      <p className="text-3xl font-bold text-purple-600">{result.analysis.content_gaps_count}</p>
                    </div>
                  </div>
                </div>
              )}

              {/* Reasoning */}
              {result.reasoning && (
                <div className="bg-white rounded-lg border border-gray-200 p-6">
                  <h2 className="text-2xl font-bold text-gray-900 mb-4">🧠 AI Reasoning</h2>
                  <div className="space-y-4">
                    {result.reasoning.executive_summary && (
                      <div>
                        <h3 className="font-semibold text-gray-900 mb-2">Executive Summary</h3>
                        <ul className="space-y-2">
                          {(Array.isArray(result.reasoning.executive_summary)
                            ? result.reasoning.executive_summary
                            : [result.reasoning.executive_summary]
                          ).map((item, idx) => (
                            <li key={idx} className="text-sm text-gray-700 flex gap-2">
                              <span className="text-green-600">✓</span>
                              <span>{item}</span>
                            </li>
                          ))}
                        </ul>
                      </div>
                    )}
                    {result.reasoning.strategic_reasoning && (
                      <div>
                        <h3 className="font-semibold text-gray-900 mb-2">Strategic Reasoning</h3>
                        <p className="text-sm text-gray-700">{result.reasoning.strategic_reasoning}</p>
                      </div>
                    )}
                  </div>
                </div>
              )}

              {/* Action Plan */}
              {result.priority_actions && result.priority_actions.length > 0 && (
                <div className="bg-white rounded-lg border border-gray-200 p-6">
                  <h2 className="text-2xl font-bold text-gray-900 mb-4">📋 Action Plan</h2>
                  <div className="space-y-3">
                    {result.priority_actions.map((action, idx) => (
                      <div key={idx} className="p-4 bg-blue-50 rounded border border-blue-200">
                        <div className="flex justify-between items-start mb-2">
                          <h3 className="font-semibold text-gray-900">{action.title}</h3>
                          <span className={`text-xs font-bold px-2 py-1 rounded ${
                            action.priority === 5 ? 'bg-red-100 text-red-700' :
                            action.priority === 4 ? 'bg-orange-100 text-orange-700' :
                            'bg-yellow-100 text-yellow-700'
                          }`}>
                            Priority {action.priority}
                          </span>
                        </div>
                        <p className="text-sm text-gray-700 mb-2">{action.reasoning}</p>
                        <p className="text-xs text-gray-600">
                          Type: <span className="font-semibold capitalize">{action.action_type}</span>
                        </p>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Confidence Score */}
              <div className="bg-gradient-to-r from-blue-50 to-purple-50 rounded-lg border border-blue-200 p-6">
                <h2 className="text-2xl font-bold text-gray-900 mb-4">✨ Confidence Score</h2>
                <div className="flex items-center gap-4">
                  <div className="text-5xl font-bold text-blue-600">
                    {(result.confidence_score * 100).toFixed(0)}%
                  </div>
                  <div>
                    <p className="text-gray-700">
                      This score reflects the confidence level in the recommendations based on data sample size and consistency.
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </>
        )}

        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-6 text-red-700 mt-8">
            {error}
          </div>
        )}
      </main>
    </div>
  )
}

export default AgentRun
