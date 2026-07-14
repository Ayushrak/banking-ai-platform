import { useQuery } from '@tanstack/react-query'
import { upiApi, loanApi } from '../lib/api'
import {
  Wallet,
  CreditCard,
  FileText,
  TrendingUp,
  ArrowUpRight,
  ArrowDownRight,
  Loader2,
} from 'lucide-react'
import { Link } from 'react-router-dom'

export default function CustomerDashboard() {
  const { data: transactions, isLoading: transactionsLoading } = useQuery({
    queryKey: ['transactions'],
    queryFn: () => upiApi.getTransactions(1, 5),
  })

  const stats = [
    {
      label: 'Account Balance',
      value: '₹2,45,678',
      change: '+12.5%',
      icon: Wallet,
      color: 'text-green-600',
      bgColor: 'bg-green-100',
    },
    {
      label: 'Credit Cards',
      value: '2 Active',
      change: '₹45,000 limit',
      icon: CreditCard,
      color: 'text-blue-600',
      bgColor: 'bg-blue-100',
    },
    {
      label: 'Active Loans',
      value: '1',
      change: '₹15.2L outstanding',
      icon: FileText,
      color: 'text-purple-600',
      bgColor: 'bg-purple-100',
    },
    {
      label: 'Investments',
      value: '₹3,25,000',
      change: '+8.2% this month',
      icon: TrendingUp,
      color: 'text-orange-600',
      bgColor: 'bg-orange-100',
    },
  ]

  const quickActions = [
    { label: 'Send Money', href: '/upi', icon: ArrowUpRight, color: 'text-blue-600' },
    { label: 'Apply for Loan', href: '/loans', icon: FileText, color: 'text-purple-600' },
    { label: 'Compare Banks', href: '/compare', icon: TrendingUp, color: 'text-orange-600' },
    { label: 'AI Assistant', href: '/chat', icon: CreditCard, color: 'text-green-600' },
  ]

  return (
    <div className="space-y-6">
      {/* Welcome */}
      <div className="card">
        <h1 className="text-2xl font-bold mb-2">Good Morning! 👋</h1>
        <p className="text-gray-600">Welcome back to your banking dashboard</p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => {
          const Icon = stat.icon
          return (
            <div key={stat.label} className="card hover:shadow-md transition-shadow">
              <div className="flex items-start justify-between mb-4">
                <div className={`w-12 h-12 rounded-lg ${stat.bgColor} ${stat.color} flex items-center justify-center`}>
                  <Icon className="w-6 h-6" />
                </div>
              </div>
              <p className="text-sm text-gray-600 mb-1">{stat.label}</p>
              <p className="text-2xl font-bold mb-1">{stat.value}</p>
              <p className="text-xs text-gray-500">{stat.change}</p>
            </div>
          )
        })}
      </div>

      {/* Quick Actions */}
      <div className="card">
        <h2 className="text-lg font-semibold mb-4">Quick Actions</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          {quickActions.map((action) => {
            const Icon = action.icon
            return (
              <Link
                key={action.label}
                to={action.href}
                className="flex flex-col items-center gap-3 p-4 rounded-lg border border-gray-200 hover:border-primary-300 hover:bg-primary-50 transition-all group"
              >
                <div className={`w-12 h-12 rounded-full bg-gray-100 ${action.color} flex items-center justify-center group-hover:scale-110 transition-transform`}>
                  <Icon className="w-6 h-6" />
                </div>
                <span className="text-sm font-medium text-center">{action.label}</span>
              </Link>
            )
          })}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Recent Transactions */}
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-lg font-semibold">Recent Transactions</h2>
            <Link to="/upi" className="text-sm text-primary-600 hover:text-primary-700">
              View All
            </Link>
          </div>

          {transactionsLoading ? (
            <div className="flex items-center justify-center py-8">
              <Loader2 className="w-6 h-6 animate-spin text-gray-400" />
            </div>
          ) : (
            <div className="space-y-3">
              {transactions?.data?.data?.slice(0, 5).map((txn: any) => (
                <div
                  key={txn.id}
                  className="flex items-center justify-between p-3 bg-gray-50 rounded-lg"
                >
                  <div className="flex items-center gap-3">
                    <div
                      className={`w-10 h-10 rounded-full flex items-center justify-center ${
                        txn.type === 'credit'
                          ? 'bg-green-100 text-green-600'
                          : 'bg-red-100 text-red-600'
                      }`}
                    >
                      {txn.type === 'credit' ? (
                        <ArrowDownRight className="w-5 h-5" />
                      ) : (
                        <ArrowUpRight className="w-5 h-5" />
                      )}
                    </div>
                    <div>
                      <p className="font-medium text-sm">{txn.toVpa || txn.fromVpa}</p>
                      <p className="text-xs text-gray-500">{txn.note || 'No note'}</p>
                    </div>
                  </div>
                  <div className="text-right">
                    <p
                      className={`font-semibold ${
                        txn.type === 'credit' ? 'text-green-600' : 'text-red-600'
                      }`}
                    >
                      {txn.type === 'credit' ? '+' : '-'}₹{txn.amount.toLocaleString('en-IN')}
                    </p>
                    <p className="text-xs text-gray-500">{txn.status}</p>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* AI Insights */}
        <div className="card bg-gradient-to-br from-primary-50 to-primary-100 border-primary-200">
          <h2 className="text-lg font-semibold mb-4 text-primary-900">
            AI-Powered Insights 🤖
          </h2>
          <div className="space-y-4">
            <div className="p-3 bg-white rounded-lg">
              <p className="text-sm font-medium mb-1">💰 Savings Opportunity</p>
              <p className="text-xs text-gray-600">
                You can save ₹3,200/month by switching to a lower-interest credit card.
                Check our comparison tool!
              </p>
            </div>
            <div className="p-3 bg-white rounded-lg">
              <p className="text-sm font-medium mb-1">📈 Investment Tip</p>
              <p className="text-xs text-gray-600">
                Based on your spending pattern, you have ₹15,000 surplus this month.
                Consider SIP investments.
              </p>
            </div>
            <div className="p-3 bg-white rounded-lg">
              <p className="text-sm font-medium mb-1">🏠 Loan Eligibility</p>
              <p className="text-xs text-gray-600">
                Your profile qualifies for home loans up to ₹50 lakhs. Check eligibility
                analysis!
              </p>
            </div>
            <Link
              to="/chat"
              className="btn btn-primary w-full text-center text-sm"
            >
              Ask AI Assistant
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}
