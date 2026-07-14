import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { upiApi } from '../lib/api'
import { Send, CheckCircle, XCircle, Clock, Loader2 } from 'lucide-react'
import { toast } from 'sonner'

export default function UpiPayments() {
  const queryClient = useQueryClient()
  const [paymentData, setPaymentData] = useState({
    toVpa: '',
    amount: '',
    note: '',
  })

  const { data: transactions, isLoading } = useQuery({
    queryKey: ['upi-transactions'],
    queryFn: () => upiApi.getTransactions(1, 20),
  })

  const paymentMutation = useMutation({
    mutationFn: () =>
      upiApi.initiatePayment({
        toVpa: paymentData.toVpa,
        amount: Number(paymentData.amount),
        note: paymentData.note,
      }),
    onSuccess: () => {
      toast.success('Payment initiated successfully!')
      setPaymentData({ toVpa: '', amount: '', note: '' })
      queryClient.invalidateQueries({ queryKey: ['upi-transactions'] })
    },
    onError: () => {
      toast.error('Payment failed')
    },
  })

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'SUCCESS':
        return <CheckCircle className="w-5 h-5 text-green-600" />
      case 'FAILED':
        return <XCircle className="w-5 h-5 text-red-600" />
      case 'PENDING':
        return <Clock className="w-5 h-5 text-yellow-600" />
      default:
        return <Clock className="w-5 h-5 text-gray-600" />
    }
  }

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Payment Form */}
        <div className="card lg:col-span-1">
          <h2 className="text-lg font-semibold mb-4">Send Money</h2>
          <form
            onSubmit={(e) => {
              e.preventDefault()
              paymentMutation.mutate()
            }}
            className="space-y-4"
          >
            <div>
              <label className="label">UPI ID</label>
              <input
                type="text"
                placeholder="name@upi"
                value={paymentData.toVpa}
                onChange={(e) =>
                  setPaymentData({ ...paymentData, toVpa: e.target.value })
                }
                className="input"
                required
              />
            </div>
            <div>
              <label className="label">Amount (₹)</label>
              <input
                type="number"
                placeholder="0"
                value={paymentData.amount}
                onChange={(e) =>
                  setPaymentData({ ...paymentData, amount: e.target.value })
                }
                className="input"
                required
              />
            </div>
            <div>
              <label className="label">Note (Optional)</label>
              <input
                type="text"
                placeholder="Payment for..."
                value={paymentData.note}
                onChange={(e) =>
                  setPaymentData({ ...paymentData, note: e.target.value })
                }
                className="input"
              />
            </div>
            <button
              type="submit"
              disabled={paymentMutation.isPending}
              className="btn btn-primary w-full flex items-center justify-center gap-2"
            >
              {paymentMutation.isPending ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  Processing...
                </>
              ) : (
                <>
                  <Send className="w-5 h-5" />
                  Send Payment
                </>
              )}
            </button>
          </form>
        </div>

        {/* Transaction History */}
        <div className="card lg:col-span-2">
          <h2 className="text-lg font-semibold mb-4">Transaction History</h2>
          {isLoading ? (
            <div className="flex items-center justify-center py-12">
              <Loader2 className="w-6 h-6 animate-spin text-gray-400" />
            </div>
          ) : (
            <div className="space-y-3 max-h-[600px] overflow-y-auto">
              {transactions?.data?.data?.map((txn: any) => (
                <div
                  key={txn.id}
                  className="flex items-center justify-between p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
                >
                  <div className="flex items-center gap-4">
                    {getStatusIcon(txn.status)}
                    <div>
                      <p className="font-medium">
                        {txn.type === 'credit' ? 'From' : 'To'}: {txn.toVpa || txn.fromVpa}
                      </p>
                      <p className="text-sm text-gray-600">{txn.note || 'No note'}</p>
                      <p className="text-xs text-gray-500">
                        {new Date(txn.createdAt).toLocaleString('en-IN')}
                      </p>
                    </div>
                  </div>
                  <div className="text-right">
                    <p
                      className={`text-lg font-semibold ${
                        txn.type === 'credit' ? 'text-green-600' : 'text-red-600'
                      }`}
                    >
                      {txn.type === 'credit' ? '+' : '-'}₹
                      {txn.amount.toLocaleString('en-IN')}
                    </p>
                    <p className="text-xs text-gray-500 capitalize">{txn.status}</p>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
