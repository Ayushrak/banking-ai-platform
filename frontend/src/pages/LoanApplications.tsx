import { FileText } from 'lucide-react'

export default function LoanApplications() {
  return (
    <div className="card">
      <div className="text-center py-12">
        <FileText className="w-16 h-16 mx-auto mb-4 text-gray-400" />
        <h2 className="text-xl font-semibold mb-2">Loan Applications</h2>
        <p className="text-gray-600">Apply for home, personal, car, or business loans</p>
        <button className="btn btn-primary mt-4">New Application</button>
      </div>
    </div>
  )
}
