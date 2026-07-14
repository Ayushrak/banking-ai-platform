import { Routes, Route, Navigate } from 'react-router-dom'
import { useAuthStore } from './stores/authStore'
import Layout from './components/Layout'
import LoginPage from './pages/LoginPage'
import CustomerDashboard from './pages/CustomerDashboard'
import ManagerDashboard from './pages/ManagerDashboard'
import UpiPayments from './pages/UpiPayments'
import LoanApplications from './pages/LoanApplications'
import DocumentUpload from './pages/DocumentUpload'
import BankComparison from './pages/BankComparison'
import AIChat from './pages/AIChat'

function App() {
  const { user } = useAuthStore()

  if (!user) {
    return <LoginPage />
  }

  return (
    <Layout>
      <Routes>
        <Route
          path="/"
          element={
            <Navigate
              to={user.role === 'manager' ? '/manager' : '/dashboard'}
              replace
            />
          }
        />
        <Route path="/dashboard" element={<CustomerDashboard />} />
        <Route path="/manager" element={<ManagerDashboard />} />
        <Route path="/upi" element={<UpiPayments />} />
        <Route path="/loans" element={<LoanApplications />} />
        <Route path="/documents" element={<DocumentUpload />} />
        <Route path="/compare" element={<BankComparison />} />
        <Route path="/chat" element={<AIChat />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </Layout>
  )
}

export default App
