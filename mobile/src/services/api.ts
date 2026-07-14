import axios from 'axios';

// API Base URLs - Update these for production
export const API_CONFIG = {
  GATEWAY: 'http://192.168.1.100:5000/api', // Replace with your server IP
  AI_SERVICE: 'http://192.168.1.100:8000',
  RAG_SERVICE: 'http://192.168.1.100:8001',
  CREW_SERVICE: 'http://192.168.1.100:8002',
};

const api = axios.create({
  baseURL: API_CONFIG.GATEWAY,
  timeout: 30000,
});

const aiApi = axios.create({
  baseURL: API_CONFIG.AI_SERVICE,
  timeout: 60000,
});

// News & Content API
export const newsApi = {
  // Fetch aggregated news with AI summarization
  getTechNews: () =>
    aiApi.get('/news/tech', {
      params: { limit: 20, hours: 24 },
    }),

  getSportsNews: () =>
    aiApi.get('/news/sports', {
      params: { limit: 20, hours: 24 },
    }),

  getStockNews: () =>
    aiApi.get('/news/stocks', {
      params: { limit: 20, hours: 24 },
    }),

  getJobNotifications: () =>
    aiApi.get('/news/jobs', {
      params: { limit: 20, categories: ['govt', 'tech', 'banking'] },
    }),

  // Get AI-summarized daily digest
  getDailyDigest: (language: string = 'en') =>
    aiApi.post('/news/digest', {
      language,
      categories: ['tech', 'sports', 'stocks', 'jobs'],
      personalized: true,
    }),

  // Translate content
  translateContent: (text: string, targetLang: string) =>
    aiApi.post('/translate', {
      text,
      target_language: targetLang,
    }),

  // Text-to-speech for news reading
  getAudioSummary: (newsId: string, language: string) =>
    aiApi.get(`/news/${newsId}/audio`, {
      params: { language },
    }),
};

// Banking API (from web frontend)
export const bankingApi = {
  getBalance: () => api.get('/account/balance'),
  getTransactions: (limit: number = 10) =>
    api.get(`/upi/transactions?pageSize=${limit}`),
  
  initiatePayment: (data: {
    toVpa: string;
    amount: number;
    note?: string;
  }) => api.post('/upi/initiate', data),

  getLoanStatus: () => api.get('/loans/status'),
  
  getAIInsights: () =>
    aiApi.get('/insights/personal', {
      params: { user_profile: true },
    }),
};

// User preferences
export const preferencesApi = {
  savePreferences: (prefs: any) =>
    api.post('/user/preferences', prefs),
  
  getPreferences: () =>
    api.get('/user/preferences'),
};

export { api, aiApi };
