import { useState } from 'react'
import { useAuthStore } from '../stores/authStore'
import { Building2, Loader2 } from 'lucide-react'
import { toast } from 'sonner'

export default function LoginPage() {
  const { setUser } = useAuthStore()
  const [isLoading, setIsLoading] = useState(false)
  const [credentials, setCredentials] = useState({
    email: 'customer@bank.com',
    password: 'password',
  })

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsLoading(true)

    // Demo login - replace with actual API call
    setTimeout(() => {
      const demoUser = {
        id: '1',
        name: 'John Doe',
        email: credentials.email,
        role: credentials.email.includes('manager') ? 'manager' : 'customer',
      } as const

      setUser(demoUser, 'demo-token-' + Date.now())
      toast.success('Login successful!')
      setIsLoading(false)
    }, 1000)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-600 via-primary-700 to-primary-900 flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        {/* Logo & Title */}
        <div className="text-center mb-8">
          <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-white text-primary-600 mb-4">
            <Building2 className="w-8 h-8" />
          </div>
          <h1 className="text-3xl font-bold text-white mb-2">Banking AI Platform</h1>
          <p className="text-primary-100">
            Production-grade banking with AI-powered features
          </p>
        </div>

        {/* Login Card */}
        <div className="bg-white rounded-2xl shadow-2xl p-8">
          <h2 className="text-2xl font-semibold mb-6">Welcome Back</h2>

          <form onSubmit={handleLogin} className="space-y-4">
            <div>
              <label className="label">Email</label>
              <input
                type="email"
                value={credentials.email}
                onChange={(e) =>
                  setCredentials({ ...credentials, email: e.target.value })
                }
                className="input"
                required
              />
            </div>

            <div>
              <label className="label">Password</label>
              <input
                type="password"
                value={credentials.password}
                onChange={(e) =>
                  setCredentials({ ...credentials, password: e.target.value })
                }
                className="input"
                required
              />
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="btn btn-primary w-full flex items-center justify-center gap-2"
            >
              {isLoading ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  Signing in...
                </>
              ) : (
                'Sign In'
              )}
            </button>
          </form>

          {/* Demo Accounts */}
          <div className="mt-6 pt-6 border-t border-gray-200">
            <p className="text-sm text-gray-600 mb-3">Demo Accounts:</p>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between items-center p-2 bg-gray-50 rounded">
                <span className="font-medium">Customer:</span>
                <button
                  onClick={() =>
                    setCredentials({ email: 'customer@bank.com', password: 'password' })
                  }
                  className="text-primary-600 hover:text-primary-700 text-xs"
                >
                  Use this
                </button>
              </div>
              <div className="flex justify-between items-center p-2 bg-gray-50 rounded">
                <span className="font-medium">Manager:</span>
                <button
                  onClick={() =>
                    setCredentials({ email: 'manager@bank.com', password: 'password' })
                  }
                  className="text-primary-600 hover:text-primary-700 text-xs"
                >
                  Use this
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Features */}
        <div className="mt-6 text-center text-primary-100 text-sm">
          <p className="mb-2">✨ 100% FREE AI Stack</p>
          <p>🤖 LangGraph • LlamaIndex • CrewAI • Ollama • Groq</p>
        </div>
      </div>
    </div>
  )
}
