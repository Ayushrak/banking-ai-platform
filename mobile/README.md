# Banking AI Mobile App - React Native

Production-ready React Native mobile application featuring AI-powered daily news digest, multilingual support, banking integration, and personalized content delivery.

---

## 🚀 Features

### News & Content
- ✅ **AI-Powered Daily Digest** - Personalized news summaries
- 📰 **Multi-Category News** - Tech, Sports, Stocks, Jobs
- 🌐 **Multilingual Support** - English, Hindi, Tamil, Telugu, Bengali
- 🔊 **Text-to-Speech** - Listen to news articles
- 🔖 **Save & Share** - Bookmark and share interesting articles
- 🔔 **Push Notifications** - Stay updated with important news

### Banking Features
- 💰 **Account Overview** - Real-time balance and transactions
- 💸 **UPI Payments** - Send money, scan QR codes
- 📊 **AI Financial Insights** - Personalized recommendations
- 📱 **Quick Actions** - Fast access to common tasks
- 🏦 **Loan Status** - Track loan applications

### AI Assistant
- 🤖 **Banking Chatbot** - AI-powered customer support
- 💡 **Smart Suggestions** - Context-aware recommendations
- 🗣️ **Voice Interaction** - Voice commands support (planned)

### Personalization
- ⚙️ **Custom Preferences** - Choose news categories, language
- 🎯 **Smart Feed** - AI learns your reading preferences
- 📅 **Scheduled Digests** - Morning and evening summaries
- 🌙 **Dark Mode** - Eye-friendly reading (planned)

---

## 📦 Installation

### Prerequisites

- **Node.js** 18+ and npm/yarn
- **Expo CLI**: `npm install -g expo-cli`
- **Expo Go App** (for testing on physical device)
- **Android Studio** (for Android development)
- **Xcode** (for iOS development, macOS only)

### Setup Steps

```bash
# Navigate to mobile directory
cd mobile

# Install dependencies
npm install

# Start Expo development server
npm start

# Run on specific platform
npm run android  # Android emulator/device
npm run ios      # iOS simulator (macOS only)
npm run web      # Web browser
```

### Environment Configuration

Update API endpoints in `src/services/api.ts`:

```typescript
export const API_CONFIG = {
  GATEWAY: 'http://YOUR_SERVER_IP:5000/api',
  AI_SERVICE: 'http://YOUR_SERVER_IP:8000',
  RAG_SERVICE: 'http://YOUR_SERVER_IP:8001',
  CREW_SERVICE: 'http://YOUR_SERVER_IP:8002',
};
```

**Note**: Replace `YOUR_SERVER_IP` with your computer's local IP (not localhost when testing on physical device).

---

## 📱 Project Structure

```
mobile/
├── App.tsx                    # Root component
├── app.json                   # Expo configuration
├── package.json               # Dependencies
├── src/
│   ├── navigation/            # Navigation setup
│   │   └── MainNavigator.tsx # Bottom tab navigation
│   ├── screens/               # App screens
│   │   ├── NewsFeedScreen.tsx      # AI news feed
│   │   ├── BankingScreen.tsx       # Banking dashboard
│   │   ├── AIAssistantScreen.tsx   # Chat assistant
│   │   └── SettingsScreen.tsx      # User preferences
│   ├── services/              # API services
│   │   └── api.ts             # API client & methods
│   └── theme.ts               # Colors & theme
└── assets/                    # Images, icons, fonts
```

---

## 🎨 Screens Overview

### 1. News Feed Screen

**Features**:
- Category tabs (AI Digest, Tech, Sports, Stocks, Jobs)
- Pull-to-refresh for latest updates
- AI-generated summaries
- Save, share, and listen actions
- Time since published

**AI Digest**:
```
✨ Your AI-Powered Daily Digest
Personalized summaries in your preferred language

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[TECH]
Apple announces new M4 chips with breakthrough performance
AI Summary: Apple's M4 processor brings 40% faster CPU
and 50% better GPU performance compared to M3...
🌐 TechCrunch • ⏱️ 2 hours ago
🔖 📤 🔊

[STOCKS]
Indian markets reach all-time high on strong Q4 results
AI Summary: Sensex crossed 75,000 mark driven by IT
and banking sector gains...
🌐 Economic Times • ⏱️ 3 hours ago
🔖 📤 🔊
```

### 2. Banking Screen

**Features**:
- Balance card with quick actions
- Recent transactions with icons
- AI financial insights
- Quick access buttons (Send, QR, Cards, Loans)

**Layout**:
```
┏━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Available Balance         ┃
┃ ₹2,45,678                ┃
┃ [+ Add Money] [↑ Transfer]┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━┛

┏━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Quick Actions             ┃
┃ [💸] [📱] [💳] [📄]      ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━┛

┏━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ ✨ AI Insights            ┃
┃ You can save ₹3,200/month ┃
┃ by switching credit cards ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

### 3. AI Assistant Screen

Voice and text-based banking assistant (implementation in progress).

### 4. Settings Screen

**Preferences**:
- **Language**: English, Hindi, Tamil, Telugu, Bengali
- **Notifications**: Push, AI summaries
- **News Categories**: Tech, Sports, Stocks, Jobs
- **About**: Version, privacy, terms

---

## 🌐 Multilingual Support

### Supported Languages

| Language | Code | Status |
|----------|------|--------|
| English | en | ✅ Active |
| हिंदी (Hindi) | hi | ✅ Active |
| தமிழ் (Tamil) | ta | ✅ Active |
| తెలుగు (Telugu) | te | ✅ Active |
| বাংলা (Bengali) | bn | ✅ Active |

### Implementation

News articles and AI summaries are automatically translated based on user preference:

```typescript
// Get digest in user's language
const digest = await newsApi.getDailyDigest('hi'); // Hindi

// Translate specific content
const translated = await newsApi.translateContent(
  'Breaking news...',
  'ta' // Tamil
);
```

---

## 🔔 Push Notifications

### Setup

```bash
# Install notification permissions
expo install expo-notifications
```

### Features

- **Daily Digest**: Morning and evening news summaries
- **Breaking News**: Important updates
- **Banking Alerts**: Transaction notifications
- **Job Alerts**: New job postings

### Example Notification

```
🌟 Your Daily Digest is Ready!
15 personalized news items across Tech, Sports, and Stocks.
Tap to read → 
```

---

## 🤖 AI Integration

### News Aggregation Flow

```
1. Fetch News from Multiple Sources
   ↓
2. AI Summarization (Groq/Ollama)
   - Extract key points
   - Generate concise summary
   - Add sentiment analysis
   ↓
3. Personalization
   - User preferences
   - Reading history
   - Interest categories
   ↓
4. Translation (if needed)
   ↓
5. Deliver to Mobile App
```

### Backend API Endpoints

```typescript
// Daily digest with AI summaries
POST /news/digest
Body: {
  language: "hi",
  categories: ["tech", "sports", "stocks", "jobs"],
  personalized: true
}

Response: {
  digest: [
    {
      title: "...",
      ai_summary: "...",
      category: "tech",
      source: "TechCrunch",
      timestamp: "2024-01-20T10:30:00Z"
    }
  ]
}

// Translate content
POST /translate
Body: {
  text: "Breaking news...",
  target_language: "ta"
}

// Text-to-speech
GET /news/{newsId}/audio?language=hi
```

---

## 📊 Performance Optimization

### Current Optimizations

1. **React Query Caching** - Reduces API calls
2. **Pull-to-Refresh** - Manual data refresh
3. **Lazy Loading** - Components loaded on demand
4. **Image Optimization** - Compressed assets

### Best Practices

```typescript
// Cache news for 5 minutes
const { data } = useQuery({
  queryKey: ['tech-news'],
  queryFn: () => newsApi.getTechNews(),
  staleTime: 5 * 60 * 1000,
});

// Prefetch on screen focus
useFocusEffect(() => {
  queryClient.prefetchQuery(['digest']);
});
```

---

## 🚀 Building for Production

### Android APK

```bash
# Install EAS CLI
npm install -g eas-cli

# Login to Expo
eas login

# Configure build
eas build:configure

# Build APK
eas build --platform android --profile preview

# Download and install APK on device
```

### iOS (macOS only)

```bash
# Build for iOS
eas build --platform ios --profile preview

# Submit to App Store
eas submit --platform ios
```

### Environment Variables

Create `eas.json`:

```json
{
  "build": {
    "production": {
      "env": {
        "API_GATEWAY": "https://your-production-api.com",
        "AI_SERVICE": "https://your-ai-service.com"
      }
    }
  }
}
```

---

## 🧪 Testing

### On Physical Device

1. Install **Expo Go** from Play Store/App Store
2. Run `npm start`
3. Scan QR code with Expo Go app
4. App loads on your device

### On Emulator

**Android**:
```bash
# Start Android emulator
npm run android
```

**iOS** (macOS only):
```bash
# Start iOS simulator
npm run ios
```

### Testing Checklist

- [ ] News feed loads correctly
- [ ] Category switching works
- [ ] Pull-to-refresh updates data
- [ ] Language change reflects immediately
- [ ] Banking balance displays
- [ ] Transactions list shows
- [ ] Settings save correctly
- [ ] Notifications work (Android/iOS)
- [ ] Deep links work
- [ ] Offline mode shows error

---

## 🔐 Security

### Best Practices

1. **No hardcoded secrets** - Use environment variables
2. **Secure storage** - Use AsyncStorage for sensitive data
3. **HTTPS only** - All API calls over HTTPS in production
4. **Token refresh** - Implement JWT token refresh
5. **Biometric auth** - Add fingerprint/face recognition

### Implementation

```typescript
// Secure token storage
import AsyncStorage from '@react-native-async-storage/async-storage';

await AsyncStorage.setItem('authToken', token);
const token = await AsyncStorage.getItem('authToken');
```

---

## 🐛 Troubleshooting

### Common Issues

**Issue**: Metro bundler not starting  
**Solution**: Clear cache with `npx expo start --clear`

**Issue**: API calls fail on physical device  
**Solution**: Update API URLs from `localhost` to local IP (e.g., `192.168.1.100`)

**Issue**: Push notifications not working  
**Solution**: Check notification permissions in device settings

**Issue**: App crashes on startup  
**Solution**: Rebuild with `npx expo start --clear` and check error logs

### Debug Mode

```bash
# Enable debug mode
npm start -- --dev-client

# View logs
npx react-native log-android  # Android
npx react-native log-ios      # iOS
```

---

## 📈 Analytics (Planned)

Track user engagement:
- News categories viewed
- Reading time per article
- Banking actions performed
- AI assistant interactions

Tools: Firebase Analytics, Mixpanel, or Amplitude

---

## 🎯 Future Enhancements

### Phase 1 (High Priority)
- [ ] Complete AI chat assistant
- [ ] Voice commands for banking
- [ ] Biometric authentication
- [ ] Offline mode with local caching
- [ ] Dark mode

### Phase 2 (Medium Priority)
- [ ] Investment portfolio tracker
- [ ] Bill payment reminders
- [ ] Expense tracking with AI categorization
- [ ] Social sharing features
- [ ] Widget for daily digest

### Phase 3 (Advanced)
- [ ] AR features for card management
- [ ] AI financial advisor
- [ ] Cryptocurrency wallet
- [ ] Smart notifications based on location
- [ ] Apple Watch & Wear OS apps

---

## 💰 Cost Analysis

### Mobile App Hosting & Distribution

| Component | Cost | Notes |
|-----------|------|-------|
| **Expo EAS Build** | FREE (limited) | 30 builds/month on free tier |
| **Google Play Store** | $25 one-time | Developer account |
| **Apple App Store** | $99/year | Developer program |
| **Push Notifications** | FREE | Using Expo Push Notifications |
| **Analytics** | FREE | Firebase free tier sufficient |

### Backend (Shared with Web)

- API Gateway: **$0** (self-hosted)
- AI Services: **$0** (Ollama + Groq free tier)
- News APIs: **$0** (NewsAPI free tier: 100 requests/day)
- Database: **$0** (PostgreSQL, Qdrant self-hosted)

**Total Monthly Cost**: **~$8** (just App Store subscription)

---

## 📚 Resources

- [Expo Documentation](https://docs.expo.dev/)
- [React Native Paper](https://callstack.github.io/react-native-paper/)
- [React Navigation](https://reactnavigation.org/)
- [React Query](https://tanstack.com/query/latest)

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

**Built with ❤️ using 100% FREE AI Stack**

🚀 **Expo** • 📱 **React Native** • 🤖 **AI-Powered** • 🌐 **Multilingual** • 💰 **$0/month Backend**
