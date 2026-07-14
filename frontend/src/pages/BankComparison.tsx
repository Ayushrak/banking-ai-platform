import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { crewApiMethods } from '../lib/api'
import { Building2, Calculator, CreditCard, Loader2, TrendingUp } from 'lucide-react'
import { toast } from 'sonner'
import { useAuthStore } from '../stores/authStore'

type ComparisonType = 'home-loan' | 'credit-card' | 'eligibility'

export default function BankComparison() {
  const { user } = useAuthStore()
  const [activeTab, setActiveTab] = useState<ComparisonType>('home-loan')
  const [result, setResult] = useState<string>('')

  // Home Loan Form
  const [homeLoanData, setHomeLoanData] = useState({
    loan_amount: 5000000,
    tenure_years: 20,
    monthly_income: 150000,
    credit_score: 750,
    employment_type: 'salaried',
    age: 35,
  })

  // Credit Card Form
  const [creditCardData, setCreditCardData] = useState({
    monthly_spend: 50000,
    spending_categories: ['dining', 'shopping', 'groceries', 'fuel'],
    annual_income: 1200000,
    credit_score: 780,
    age: 30,
  })

  // Eligibility Form
  const [eligibilityData, setEligibilityData] = useState({
    loan_type: 'home',
    loan_amount: 8000000,
    monthly_income: 120000,
    credit_score: 680,
    existing_emi: 15000,
    employment_type: 'salaried',
    age: 40,
    job_tenure_years: 3,
  })

  const homeLoanMutation = useMutation({
    mutationFn: () =>
      crewApiMethods.compareHomeLoans({
        loan_amount: homeLoanData.loan_amount,
        tenure_years: homeLoanData.tenure_years,
        applicant_profile: {
          monthly_income: homeLoanData.monthly_income,
          credit_score: homeLoanData.credit_score,
          employment_type: homeLoanData.employment_type,
          age: homeLoanData.age,
        },
        use_groq: false,
      }),
    onSuccess: (response) => {
      setResult(response.data.report)
      toast.success('Comparison complete!')
    },
    onError: () => {
      toast.error('Comparison failed')
    },
  })

  const creditCardMutation = useMutation({
    mutationFn: () =>
      crewApiMethods.compareCreditCards({
        monthly_spend: creditCardData.monthly_spend,
        spending_categories: creditCardData.spending_categories,
        user_profile: {
          annual_income: creditCardData.annual_income,
          credit_score: creditCardData.credit_score,
          age: creditCardData.age,
        },
        use_groq: false,
      }),
    onSuccess: (response) => {
      setResult(response.data.report)
      toast.success('Comparison complete!')
    },
    onError: () => {
      toast.error('Comparison failed')
    },
  })

  const eligibilityMutation = useMutation({
    mutationFn: () =>
      crewApiMethods.analyzeLoanEligibility({
        loan_type: eligibilityData.loan_type,
        loan_amount: eligibilityData.loan_amount,
        applicant_data: {
          monthly_income: eligibilityData.monthly_income,
          credit_score: eligibilityData.credit_score,
          existing_loans: [{ type: 'car_loan', emi: eligibilityData.existing_emi }],
          employment_type: eligibilityData.employment_type,
          age: eligibilityData.age,
          job_tenure_years: eligibilityData.job_tenure_years,
        },
        use_groq: false,
      }),
    onSuccess: (response) => {
      setResult(response.data.report)
      toast.success('Analysis complete!')
    },
    onError: () => {
      toast.error('Analysis failed')
    },
  })

  const renderHomeLoanForm = () => (
    <div className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label className="label">Loan Amount (₹)</label>
          <input
            type="number"
            value={homeLoanData.loan_amount}
            onChange={(e) =>
              setHomeLoanData({ ...homeLoanData, loan_amount: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Tenure (Years)</label>
          <input
            type="number"
            value={homeLoanData.tenure_years}
            onChange={(e) =>
              setHomeLoanData({ ...homeLoanData, tenure_years: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Monthly Income (₹)</label>
          <input
            type="number"
            value={homeLoanData.monthly_income}
            onChange={(e) =>
              setHomeLoanData({ ...homeLoanData, monthly_income: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Credit Score</label>
          <input
            type="number"
            value={homeLoanData.credit_score}
            onChange={(e) =>
              setHomeLoanData({ ...homeLoanData, credit_score: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Employment Type</label>
          <select
            value={homeLoanData.employment_type}
            onChange={(e) =>
              setHomeLoanData({ ...homeLoanData, employment_type: e.target.value })
            }
            className="input"
          >
            <option value="salaried">Salaried</option>
            <option value="self-employed">Self-Employed</option>
          </select>
        </div>
        <div>
          <label className="label">Age</label>
          <input
            type="number"
            value={homeLoanData.age}
            onChange={(e) =>
              setHomeLoanData({ ...homeLoanData, age: Number(e.target.value) })
            }
            className="input"
          />
        </div>
      </div>
      <button
        onClick={() => homeLoanMutation.mutate()}
        disabled={homeLoanMutation.isPending}
        className="btn btn-primary w-full flex items-center justify-center gap-2"
      >
        {homeLoanMutation.isPending ? (
          <>
            <Loader2 className="w-5 h-5 animate-spin" />
            Analyzing... (This may take 1-2 minutes)
          </>
        ) : (
          <>
            <Calculator className="w-5 h-5" />
            Compare Home Loans
          </>
        )}
      </button>
    </div>
  )

  const renderCreditCardForm = () => (
    <div className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label className="label">Monthly Spending (₹)</label>
          <input
            type="number"
            value={creditCardData.monthly_spend}
            onChange={(e) =>
              setCreditCardData({ ...creditCardData, monthly_spend: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Annual Income (₹)</label>
          <input
            type="number"
            value={creditCardData.annual_income}
            onChange={(e) =>
              setCreditCardData({ ...creditCardData, annual_income: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Credit Score</label>
          <input
            type="number"
            value={creditCardData.credit_score}
            onChange={(e) =>
              setCreditCardData({ ...creditCardData, credit_score: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Age</label>
          <input
            type="number"
            value={creditCardData.age}
            onChange={(e) =>
              setCreditCardData({ ...creditCardData, age: Number(e.target.value) })
            }
            className="input"
          />
        </div>
      </div>
      <div>
        <label className="label">Spending Categories</label>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-2">
          {['dining', 'shopping', 'groceries', 'fuel', 'travel', 'entertainment'].map(
            (category) => (
              <label key={category} className="flex items-center gap-2">
                <input
                  type="checkbox"
                  checked={creditCardData.spending_categories.includes(category)}
                  onChange={(e) => {
                    if (e.target.checked) {
                      setCreditCardData({
                        ...creditCardData,
                        spending_categories: [
                          ...creditCardData.spending_categories,
                          category,
                        ],
                      })
                    } else {
                      setCreditCardData({
                        ...creditCardData,
                        spending_categories: creditCardData.spending_categories.filter(
                          (c) => c !== category
                        ),
                      })
                    }
                  }}
                  className="rounded"
                />
                <span className="text-sm capitalize">{category}</span>
              </label>
            )
          )}
        </div>
      </div>
      <button
        onClick={() => creditCardMutation.mutate()}
        disabled={creditCardMutation.isPending}
        className="btn btn-primary w-full flex items-center justify-center gap-2"
      >
        {creditCardMutation.isPending ? (
          <>
            <Loader2 className="w-5 h-5 animate-spin" />
            Analyzing... (This may take 1-2 minutes)
          </>
        ) : (
          <>
            <CreditCard className="w-5 h-5" />
            Compare Credit Cards
          </>
        )}
      </button>
    </div>
  )

  const renderEligibilityForm = () => (
    <div className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label className="label">Loan Type</label>
          <select
            value={eligibilityData.loan_type}
            onChange={(e) =>
              setEligibilityData({ ...eligibilityData, loan_type: e.target.value })
            }
            className="input"
          >
            <option value="home">Home Loan</option>
            <option value="personal">Personal Loan</option>
            <option value="car">Car Loan</option>
            <option value="business">Business Loan</option>
          </select>
        </div>
        <div>
          <label className="label">Loan Amount (₹)</label>
          <input
            type="number"
            value={eligibilityData.loan_amount}
            onChange={(e) =>
              setEligibilityData({ ...eligibilityData, loan_amount: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Monthly Income (₹)</label>
          <input
            type="number"
            value={eligibilityData.monthly_income}
            onChange={(e) =>
              setEligibilityData({
                ...eligibilityData,
                monthly_income: Number(e.target.value),
              })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Credit Score</label>
          <input
            type="number"
            value={eligibilityData.credit_score}
            onChange={(e) =>
              setEligibilityData({ ...eligibilityData, credit_score: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Existing EMI (₹)</label>
          <input
            type="number"
            value={eligibilityData.existing_emi}
            onChange={(e) =>
              setEligibilityData({ ...eligibilityData, existing_emi: Number(e.target.value) })
            }
            className="input"
          />
        </div>
        <div>
          <label className="label">Job Tenure (Years)</label>
          <input
            type="number"
            value={eligibilityData.job_tenure_years}
            onChange={(e) =>
              setEligibilityData({
                ...eligibilityData,
                job_tenure_years: Number(e.target.value),
              })
            }
            className="input"
          />
        </div>
      </div>
      <button
        onClick={() => eligibilityMutation.mutate()}
        disabled={eligibilityMutation.isPending}
        className="btn btn-primary w-full flex items-center justify-center gap-2"
      >
        {eligibilityMutation.isPending ? (
          <>
            <Loader2 className="w-5 h-5 animate-spin" />
            Analyzing... (This may take 1-2 minutes)
          </>
        ) : (
          <>
            <TrendingUp className="w-5 h-5" />
            Analyze Eligibility
          </>
        )}
      </button>
    </div>
  )

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="card">
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center">
            <Building2 className="w-6 h-6" />
          </div>
          <div>
            <h2 className="text-xl font-semibold">Bank Product Comparison</h2>
            <p className="text-sm text-gray-600">
              AI-powered multi-agent analysis for best banking products
            </p>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Input Form */}
        <div className="card">
          <div className="flex gap-2 mb-6 border-b border-gray-200">
            {[
              { id: 'home-loan', label: 'Home Loan', icon: Building2 },
              { id: 'credit-card', label: 'Credit Card', icon: CreditCard },
              { id: 'eligibility', label: 'Eligibility', icon: TrendingUp },
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => {
                  setActiveTab(tab.id as ComparisonType)
                  setResult('')
                }}
                className={`flex items-center gap-2 px-4 py-2 border-b-2 transition-colors ${
                  activeTab === tab.id
                    ? 'border-primary-600 text-primary-600'
                    : 'border-transparent text-gray-600 hover:text-gray-900'
                }`}
              >
                <tab.icon className="w-4 h-4" />
                {tab.label}
              </button>
            ))}
          </div>

          {activeTab === 'home-loan' && renderHomeLoanForm()}
          {activeTab === 'credit-card' && renderCreditCardForm()}
          {activeTab === 'eligibility' && renderEligibilityForm()}

          <div className="mt-4 p-3 bg-blue-50 border border-blue-200 rounded-lg">
            <p className="text-sm text-blue-800">
              <strong>💡 Powered by CrewAI:</strong> 4 specialized agents (Researcher,
              Analyst, Calculator, Report Writer) collaborate to provide comprehensive
              analysis at $0 cost!
            </p>
          </div>
        </div>

        {/* Results */}
        <div className="card">
          <h3 className="text-lg font-semibold mb-4">Analysis Report</h3>
          {result ? (
            <div className="bg-gray-50 rounded-lg p-4 max-h-[600px] overflow-y-auto">
              <pre className="whitespace-pre-wrap text-sm font-mono">{result}</pre>
            </div>
          ) : (
            <div className="text-center py-12 text-gray-500">
              <Building2 className="w-12 h-12 mx-auto mb-3 opacity-50" />
              <p>Fill the form and click Compare to see AI-powered analysis</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
