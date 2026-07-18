import React from 'react'
import { TrendingUp, TrendingDown } from 'lucide-react'

export const MetricsCard = ({ title, value, unit = '', icon: Icon, trend, color = 'blue' }) => {
  const colorClasses = {
    blue: 'bg-blue-50 border-blue-200',
    green: 'bg-green-50 border-green-200',
    red: 'bg-red-50 border-red-200',
    purple: 'bg-purple-50 border-purple-200',
  }

  const textColorClasses = {
    blue: 'text-blue-600',
    green: 'text-green-600',
    red: 'text-red-600',
    purple: 'text-purple-600',
  }

  return (
    <div className={`p-6 rounded-lg border ${colorClasses[color]}`}>
      <div className="flex justify-between items-start">
        <div>
          <p className="text-gray-600 text-sm font-medium">{title}</p>
          <p className={`text-3xl font-bold mt-2 ${textColorClasses[color]}`}>
            {typeof value === 'number' ? value.toLocaleString() : value}
            <span className="text-lg text-gray-500 ml-1">{unit}</span>
          </p>
          {trend && (
            <div className="flex items-center gap-1 mt-2">
              {trend.direction === 'up' ? (
                <TrendingUp className="w-4 h-4 text-green-500" />
              ) : (
                <TrendingDown className="w-4 h-4 text-red-500" />
              )}
              <span className={trend.direction === 'up' ? 'text-green-600' : 'text-red-600'}>
                {Math.abs(trend.change_pct)}%
              </span>
            </div>
          )}
        </div>
        {Icon && <Icon className={`w-8 h-8 ${textColorClasses[color]} opacity-20`} />}
      </div>
    </div>
  )
}

export default MetricsCard
