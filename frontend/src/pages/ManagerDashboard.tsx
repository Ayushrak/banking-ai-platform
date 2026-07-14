import { Users, FileText, TrendingUp, AlertCircle } from 'lucide-react'

export default function ManagerDashboard() {
  const stats = [
    { label: 'Total Customers', value: '1,234', icon: Users, color: 'blue' },
    { label: 'Pending Applications', value: '45', icon: FileText, color: 'orange' },
    { label: 'Approved Today', value: '23', icon: TrendingUp, color: 'green' },
    { label: 'Flagged Documents', value: '8', icon: AlertCircle, color: 'red' },
  ]

  return (
    <div className="space-y-6">
      <div className="card">
        <h1 className="text-2xl font-bold mb-2">Manager Dashboard</h1>
        <p className="text-gray-600">Overview of banking operations</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => {
          const Icon = stat.icon
          return (
            <div key={stat.label} className="card">
              <Icon className={`w-8 h-8 text-${stat.color}-600 mb-3`} />
              <p className="text-sm text-gray-600">{stat.label}</p>
              <p className="text-3xl font-bold mt-2">{stat.value}</p>
            </div>
          )
        })}
      </div>
    </div>
  )
}
