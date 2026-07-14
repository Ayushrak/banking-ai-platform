import { Upload, FileText } from 'lucide-react'
import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { documentApi } from '../lib/api'
import { toast } from 'sonner'

export default function DocumentUpload() {
  const [file, setFile] = useState<File | null>(null)

  const uploadMutation = useMutation({
    mutationFn: (file: File) =>
      documentApi.upload(file, {
        category: 'loan_application',
        uploaded_by: 'user',
      }),
    onSuccess: () => {
      toast.success('Document uploaded successfully!')
      setFile(null)
    },
    onError: () => {
      toast.error('Upload failed')
    },
  })

  return (
    <div className="card max-w-2xl mx-auto">
      <div className="text-center">
        <div className="w-16 h-16 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center mx-auto mb-4">
          <Upload className="w-8 h-8" />
        </div>
        <h2 className="text-xl font-semibold mb-2">Document Upload</h2>
        <p className="text-gray-600 mb-6">
          Upload documents for loan applications, KYC, or other banking needs
        </p>

        <div className="border-2 border-dashed border-gray-300 rounded-lg p-12 hover:border-primary-400 transition-colors">
          <input
            type="file"
            onChange={(e) => setFile(e.target.files?.[0] || null)}
            className="hidden"
            id="file-upload"
          />
          <label
            htmlFor="file-upload"
            className="cursor-pointer flex flex-col items-center"
          >
            <FileText className="w-12 h-12 text-gray-400 mb-3" />
            <p className="text-sm text-gray-600 mb-2">
              {file ? file.name : 'Click to select file'}
            </p>
            <p className="text-xs text-gray-500">PDF, PNG, JPG up to 10MB</p>
          </label>
        </div>

        {file && (
          <button
            onClick={() => uploadMutation.mutate(file)}
            disabled={uploadMutation.isPending}
            className="btn btn-primary mt-6"
          >
            {uploadMutation.isPending ? 'Uploading...' : 'Upload Document'}
          </button>
        )}
      </div>
    </div>
  )
}
