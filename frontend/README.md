# Banking AI Platform - Frontend

Production-grade React frontend with TypeScript, featuring customer portal, manager dashboard, AI chatbot with voice support, and bank comparison tools.

---

## 🚀 Features

### Core Features
- ✅ **Customer Dashboard** - Account overview, quick actions, AI insights
- ✅ **Manager Dashboard** - Operations overview, application management
- ✅ **UPI Payments** - Send money, transaction history, real-time updates
- ✅ **Loan Applications** - Apply for loans, track applications
- ✅ **Document Upload** - Upload and manage documents with AI analysis
- ✅ **Bank Comparison** - AI-powered multi-agent product comparison
- ✅ **AI Chat Assistant** - Voice + text chat with banking AI

### AI-Powered Features
- 🤖 **Voice Interaction** - Speech-to-text input, text-to-speech responses
- 🧠 **CrewAI Integration** - Multi-agent collaboration for complex analysis
- 📚 **RAG-powered Responses** - Context-aware answers from banking knowledge
- 💡 **Smart Insights** - Personalized recommendations based on user data

### Technical Features
- ⚡ **Vite** - Lightning-fast build tool
- 🎨 **Tailwind CSS** - Utility-first styling
- 📱 **Responsive Design** - Mobile, tablet, desktop optimized
- 🔄 **React Query** - Efficient data fetching and caching
- 🗃️ **Zustand** - Lightweight state management
- 🎭 **Framer Motion** - Smooth animations (optional)
- 🔔 **Sonner** - Beautiful toast notifications

---

## 📦 Installation

### Prerequisites
- Node.js 18+ and npm/yarn
- Backend services running (.NET API Gateway, AI services)

### Steps

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create environment file (optional)
cp .env.example .env

# Start development server
npm run dev

# Access at http://localhost:3000
```

---

## 🏗️ Project Structure

```
frontend/
├── src/
│   ├── components/          # Reusable components
│   │   └── Layout.tsx      # Main layout with sidebar
│   ├── pages/              # Page components
│   │   ├── LoginPage.tsx
│   │   ├── CustomerDashboard.tsx
│   │   ├── ManagerDashboard.tsx
│   │   ├── UpiPayments.tsx
│   │   ├── LoanApplications.tsx
│   │   ├── DocumentUpload.tsx
│   │   ├── BankComparison.tsx  # CrewAI integration
│   │   └── AIChat.tsx          # Voice + text chat
│   ├── stores/             # State management
│   │   └── authStore.ts    # Authentication state
│   ├── lib/                # Utilities
│   │   └── api.ts          # API client and methods
│   ├── App.tsx             # Main app with routing
│   ├── main.tsx            # Entry point
│   └── index.css           # Global styles
├── public/                 # Static assets
├── index.html              # HTML template
├── package.json            # Dependencies
├── tsconfig.json           # TypeScript config
├── vite.config.ts          # Vite config
└── tailwind.config.js      # Tailwind config
```

---

## 🔌 API Integration

### Backend Services

The frontend connects to multiple backend services:

| Service | Port | Purpose |
|---------|------|---------|
| **API Gateway** | 5000 | .NET microservices (UPI, Loans, Auth) |
| **AI Service** | 8000 | LangGraph workflows, chat |
| **RAG Service** | 8001 | LlamaIndex document retrieval |
| **Crew Service** | 8002 | CrewAI multi-agent analysis |

### API Configuration

In `src/lib/api.ts`:

```typescript
export const API_GATEWAY = 'http://localhost:5000/api'
export const AI_SERVICE = 'http://localhost:8000'
export const RAG_SERVICE = 'http://localhost:8001'
export const CREW_SERVICE = 'http://localhost:8002'
```

### Example API Calls

```typescript
import { upiApi, chatApi, crewApiMethods } from '@/lib/api'

// UPI Payment
await upiApi.initiatePayment({
  toVpa: 'john@upi',
  amount: 1000,
  note: 'Payment'
})

// AI Chat
const response = await chatApi.sendMessage('What are UPI limits?')

// Bank Comparison (CrewAI)
const comparison = await crewApiMethods.compareHomeLoans({
  loan_amount: 5000000,
  tenure_years: 20,
  applicant_profile: {
    monthly_income: 150000,
    credit_score: 750
  }
})
```

---

## 🎨 Styling Guide

### Tailwind CSS Classes

Pre-defined utility classes in `src/index.css`:

```tsx
// Buttons
<button className="btn btn-primary">Primary</button>
<button className="btn btn-secondary">Secondary</button>
<button className="btn btn-outline">Outline</button>

// Cards
<div className="card">Content</div>

// Inputs
<input className="input" />
<label className="label">Label</label>
```

### Color Scheme

Primary colors defined in `tailwind.config.js`:
- Primary: Blue shades (primary-50 to primary-950)
- Customizable via Tailwind config

---

## 🤖 AI Features Implementation

### 1. Voice Chat (AIChat.tsx)

**Speech-to-Text**:
```typescript
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition
const recognition = new SpeechRecognition()
recognition.lang = 'en-IN'
recognition.onresult = (event) => {
  const transcript = event.results[0][0].transcript
  setInput(transcript)
}
```

**Text-to-Speech**:
```typescript
const utterance = new SpeechSynthesisUtterance(response)
utterance.lang = 'en-IN'
speechSynthesis.speak(utterance)
```

### 2. Bank Comparison (BankComparison.tsx)

**CrewAI Integration**:
```typescript
const comparison = await crewApiMethods.compareHomeLoans({
  loan_amount: 5000000,
  tenure_years: 20,
  applicant_profile: {
    monthly_income: 150000,
    credit_score: 750,
    employment_type: 'salaried',
    age: 35
  },
  use_groq: false  // Use Ollama (local) or Groq (cloud)
})

// Returns comprehensive report from 4 AI agents:
// - Researcher: Gathers product info
// - Analyst: Compares features
// - Calculator: Computes costs
// - Report Writer: Creates summary
```

### 3. Real-time Updates

**React Query** for data fetching:
```typescript
const { data, isLoading } = useQuery({
  queryKey: ['transactions'],
  queryFn: () => upiApi.getTransactions(),
  refetchInterval: 30000  // Refetch every 30s
})
```

---

## 🔐 Authentication

### Login Flow

1. User enters credentials on `LoginPage`
2. Demo login creates mock user (replace with actual API)
3. User and token stored in Zustand + localStorage
4. Protected routes check auth state

### Demo Accounts

| Role | Email | Password |
|------|-------|----------|
| Customer | customer@bank.com | password |
| Manager | manager@bank.com | password |

### Auth Store

```typescript
import { useAuthStore } from '@/stores/authStore'

// In component
const { user, token, setUser, logout } = useAuthStore()

// Set user after login
setUser(userData, 'jwt-token')

// Check if authenticated
if (!user) return <LoginPage />

// Logout
logout()
```

---

## 📱 Responsive Design

### Breakpoints (Tailwind)

- **sm**: 640px (mobile landscape)
- **md**: 768px (tablet)
- **lg**: 1024px (desktop)
- **xl**: 1280px (large desktop)

### Example
```tsx
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
  {/* 1 col mobile, 2 cols tablet, 4 cols desktop */}
</div>
```

---

## 🧪 Testing

### Run Tests (when implemented)

```bash
# Unit tests
npm run test

# E2E tests
npm run test:e2e
```

### Manual Testing Checklist

- [ ] Login with customer account
- [ ] Login with manager account
- [ ] Send UPI payment
- [ ] View transaction history
- [ ] Upload document
- [ ] Compare home loans (CrewAI)
- [ ] Compare credit cards (CrewAI)
- [ ] Chat with AI assistant
- [ ] Use voice input in chat
- [ ] Navigate all pages
- [ ] Responsive on mobile/tablet

---

## 🚀 Build & Deploy

### Production Build

```bash
# Build for production
npm run build

# Output in dist/ folder
# Optimized, minified, tree-shaken

# Preview production build
npm run preview
```

### Environment Variables

Create `.env` file:

```bash
VITE_API_GATEWAY=http://localhost:5000/api
VITE_AI_SERVICE=http://localhost:8000
VITE_RAG_SERVICE=http://localhost:8001
VITE_CREW_SERVICE=http://localhost:8002
```

Access in code:
```typescript
const apiUrl = import.meta.env.VITE_API_GATEWAY
```

### Docker Deployment

```dockerfile
FROM node:18-alpine as build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

---

## 📊 Performance Optimization

### Current Optimizations

1. **Code Splitting** - Automatic route-based splitting by Vite
2. **Lazy Loading** - Components loaded on demand
3. **React Query Caching** - Reduces API calls
4. **Tailwind Purging** - Removes unused CSS
5. **Image Optimization** - Use WebP, lazy loading

### Best Practices

```typescript
// Lazy load heavy components
const BankComparison = lazy(() => import('./pages/BankComparison'))

// Memoize expensive calculations
const expensiveValue = useMemo(() => computeExpensive(data), [data])

// Debounce search input
const debouncedSearch = useDebouncedValue(searchTerm, 500)
```

---

## 🔧 Development Tips

### Hot Module Replacement

Vite provides instant HMR - changes reflect immediately without full reload.

### VS Code Extensions

Recommended:
- ESLint
- Prettier
- Tailwind CSS IntelliSense
- TypeScript and JavaScript Language Features

### Debugging

```typescript
// React Query Devtools (add to App.tsx)
import { ReactQueryDevtools } from '@tanstack/react-query-devtools'

function App() {
  return (
    <>
      {/* Your app */}
      <ReactQueryDevtools initialIsOpen={false} />
    </>
  )
}
```

---

## 🎯 Future Enhancements

### Phase 1 (High Priority)
- [ ] Complete loan application flow
- [ ] Document analysis with AI
- [ ] Investment portfolio tracker
- [ ] Credit score monitoring
- [ ] Bill payment integration

### Phase 2 (Medium Priority)
- [ ] Dark mode support
- [ ] Multi-language support (Hindi, Tamil, etc.)
- [ ] Progressive Web App (PWA)
- [ ] Push notifications
- [ ] Biometric authentication

### Phase 3 (Advanced)
- [ ] Real-time stock market data
- [ ] Cryptocurrency wallet integration
- [ ] AI financial advisor
- [ ] Automated savings rules
- [ ] Social payments

---

## 🐛 Troubleshooting

### Common Issues

**Issue**: API calls fail with CORS error  
**Solution**: Ensure backend has CORS enabled for `http://localhost:3000`

**Issue**: Voice recognition not working  
**Solution**: Use HTTPS or localhost. Chrome requires secure context for speech API

**Issue**: Build fails with memory error  
**Solution**: Increase Node memory: `NODE_OPTIONS=--max_old_space_size=4096 npm run build`

**Issue**: Tailwind styles not applying  
**Solution**: Check `tailwind.config.js` content paths include your components

---

## 📚 Resources

- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)
- [Tailwind CSS](https://tailwindcss.com/)
- [React Query](https://tanstack.com/query/latest)
- [Zustand](https://zustand-demo.pmnd.rs/)

---

## 💰 Cost Analysis

### Frontend Hosting

| Provider | Cost | Features |
|----------|------|----------|
| **Vercel** | FREE | Unlimited bandwidth, automatic HTTPS |
| **Netlify** | FREE | 100GB bandwidth/month |
| **Cloudflare Pages** | FREE | Unlimited bandwidth |
| **AWS S3 + CloudFront** | ~$1-5/month | Pay per use |

**Our Choice**: Vercel/Netlify FREE tier for hosting = **$0/month**

### Total Stack Cost

- Frontend Hosting: **$0**
- Backend (.NET): **$0** (self-hosted)
- AI Services: **$0** (Ollama + Groq free tier)
- Database: **$0** (PostgreSQL, Qdrant, Neo4j self-hosted)

**Grand Total: $0/month** 🎉

---

**Built with ❤️ using 100% FREE stack**
