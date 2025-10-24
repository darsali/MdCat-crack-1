# Study Buddy System - Complete Guide

## 🎯 Overview
The Study Buddy System connects students based on their academic goals, strengths, and study schedules for collaborative learning.

## ✨ Current Features

### 1. **Smart Matching Algorithm**
```typescript
Match Score =
  Common Subjects (40%) +
  Similar Goals (30%) +
  Compatible Schedule (20%) +
  Study Preferences (10%)
```

### 2. **Real-time Status**
- 🟢 **Online**: User is active and available for instant chat
- 🟡 **Away**: User is idle but can receive messages
- ⚫ **Offline**: User is not available (messages queued)

### 3. **Live Chat System**
- One-on-one messaging
- Real-time message delivery
- Typing indicators
- Message timestamps
- Read receipts (coming soon)

## 📊 Data Structure

### StudyBuddy Interface
```typescript
interface StudyBuddy {
  id: string;              // Unique user identifier
  name: string;            // Full name
  avatar: string;          // First letter or profile picture
  status: 'online' | 'away' | 'offline';
  matchPercent: number;    // 0-100% compatibility score
  goals: string[];         // e.g., ['MDCAT 2025', 'Top 10%']
  strengths: string[];     // e.g., ['Biology', 'Chemistry']
  schedule: string;        // e.g., 'Evening study', 'Morning'
  lastActive: string;      // ISO timestamp
}
```

### Chat Message Structure
```typescript
interface ChatMessage {
  id: string;
  sender: string;          // 'You' or buddy's name
  receiver: string;
  message: string;
  timestamp: Date;
  read: boolean;          // Read status
  type: 'text' | 'file' | 'image'; // Future support
}
```

## 🚀 How It Works

### 1. **Finding Study Buddies**
```typescript
// Automatic matching based on user profile
const matches = await findStudyBuddies(userProfile);

// Display top 2 matches
studyBuddies.slice(0, 2).map(buddy => ...)
```

### 2. **Connecting with a Buddy**
```typescript
// When user clicks "Connect Now" or "Send Message"
handleConnectBuddy(buddy);

// Opens chat modal
setShowChatModal(true);
setSelectedBuddy(buddy);
```

### 3. **Sending Messages**
```typescript
handleSendMessage() {
  // Add message to local state
  setChatMessages([...chatMessages, newMessage]);

  // Send to backend via WebSocket
  socket.emit('message', { to: buddy.id, text: message });
}
```

## 🔧 Backend Integration Guide

### Required API Endpoints

#### 1. **GET /api/buddies/matches**
Fetch compatible study buddies
```json
Request Headers: {
  "Authorization": "Bearer <token>"
}

Response: {
  "matches": [
    {
      "id": "user123",
      "name": "Maria Iqbal",
      "avatar": "M",
      "status": "online",
      "matchPercent": 87,
      "goals": ["MDCAT 2025"],
      "strengths": ["Biology", "Chemistry"],
      "schedule": "Evening study"
    }
  ]
}
```

#### 2. **POST /api/buddies/connect**
Initiate connection with a buddy
```json
Request: {
  "buddyId": "user123"
}

Response: {
  "connectionId": "conn456",
  "chatRoomId": "room789",
  "status": "connected"
}
```

#### 3. **WebSocket Events**
```javascript
// Connect to WebSocket
const socket = io('wss://api.yourapp.com');

// Listen for messages
socket.on('message', (data) => {
  addMessageToChat(data);
});

// Send message
socket.emit('message', {
  to: buddyId,
  text: message,
  timestamp: new Date()
});

// Status updates
socket.on('status_change', (data) => {
  updateBuddyStatus(data.userId, data.status);
});
```

### Database Schema

#### Users Table
```sql
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  email VARCHAR(255) UNIQUE NOT NULL,
  avatar VARCHAR(255),
  status VARCHAR(20) DEFAULT 'offline',
  goals TEXT[],
  strengths TEXT[],
  study_schedule VARCHAR(100),
  last_active TIMESTAMP DEFAULT NOW(),
  created_at TIMESTAMP DEFAULT NOW()
);
```

#### Connections Table
```sql
CREATE TABLE buddy_connections (
  id SERIAL PRIMARY KEY,
  user1_id INT REFERENCES users(id),
  user2_id INT REFERENCES users(id),
  status VARCHAR(20) DEFAULT 'pending',
  match_score INT,
  connected_at TIMESTAMP DEFAULT NOW(),
  UNIQUE(user1_id, user2_id)
);
```

#### Messages Table
```sql
CREATE TABLE chat_messages (
  id SERIAL PRIMARY KEY,
  sender_id INT REFERENCES users(id),
  receiver_id INT REFERENCES users(id),
  message TEXT NOT NULL,
  read BOOLEAN DEFAULT FALSE,
  sent_at TIMESTAMP DEFAULT NOW()
);
```

## 🎨 UI Features

### Empty State
When no buddies are found:
```
👥
No study buddies found
Complete your profile to find matches
```

### Chat Modal
- Full-screen modal with gradient header
- Scrollable message area
- Input field with Enter key support
- Close button (×)
- Status indicator
- Helpful tips

### Buddy Cards
- Color-coded by status (green/purple/gray)
- Match percentage display
- Goals, strengths, and schedule
- Action buttons with emojis
- Responsive design

## 🔐 Security & Privacy

### Required Features
1. **User Authentication**
   - JWT tokens for API requests
   - Secure WebSocket connections

2. **Privacy Controls**
   - Block/report users
   - Control visibility settings
   - Opt-out from matching

3. **Message Moderation**
   - Content filtering
   - Spam detection
   - Report mechanism

## 🧪 Testing Guide

### Manual Testing
```typescript
// Add test buddies
const testBuddies = [
  {
    id: '1',
    name: 'Maria Iqbal',
    avatar: 'M',
    status: 'online',
    matchPercent: 87,
    goals: ['MDCAT 2025'],
    strengths: ['Biology', 'Chemistry'],
    schedule: 'Evening study',
    lastActive: new Date().toISOString()
  },
  {
    id: '2',
    name: 'Omar Farooq',
    avatar: 'O',
    status: 'away',
    matchPercent: 82,
    goals: ['MDCAT 2025'],
    strengths: ['Physics', 'Math'],
    schedule: 'Morning study',
    lastActive: new Date().toISOString()
  }
];

setStudyBuddies(testBuddies);
```

### Unit Tests
```javascript
describe('Study Buddy System', () => {
  test('calculates match percentage correctly', () => {
    const score = calculateMatchPercentage(buddy, userProfile);
    expect(score).toBeGreaterThanOrEqual(0);
    expect(score).toBeLessThanOrEqual(100);
  });

  test('sends message successfully', () => {
    handleSendMessage();
    expect(chatMessages).toHaveLength(1);
  });
});
```

## 📱 Mobile Responsive

- Full-screen chat on mobile devices
- Touch-friendly buttons
- Optimized message bubbles
- Swipe gestures (future)

## 🚧 Roadmap

### Phase 1 (Current) ✅
- [x] Basic matching display
- [x] Chat modal UI
- [x] Empty states
- [x] Status indicators

### Phase 2 (Next)
- [ ] Backend integration
- [ ] Real-time messaging
- [ ] User profiles
- [ ] Notification system

### Phase 3 (Future)
- [ ] Group study rooms
- [ ] Voice/video calls
- [ ] File sharing
- [ ] Study sessions scheduling
- [ ] Achievement sharing
- [ ] Buddy recommendations AI

## 💡 Usage Examples

### For Students
1. Complete your profile with goals and strengths
2. Browse matched study buddies
3. Connect with compatible peers
4. Start chatting and helping each other
5. Schedule study sessions together

### For Implementation
```typescript
// Initialize WebSocket connection
useEffect(() => {
  const socket = io(process.env.NEXT_PUBLIC_WS_URL);

  socket.on('connect', () => {
    console.log('Connected to chat server');
  });

  socket.on('message', (data) => {
    setChatMessages(prev => [...prev, data]);
  });

  return () => socket.disconnect();
}, []);
```

## 🎓 Best Practices

1. **Matching Algorithm**
   - Update match scores daily
   - Consider time zones
   - Factor in past interactions

2. **Chat Etiquette**
   - Display community guidelines
   - Auto-moderate inappropriate content
   - Encourage positive interactions

3. **Performance**
   - Lazy load chat history
   - Paginate buddy list
   - Cache frequently accessed data

---

**Status**: Ready for backend integration
**Last Updated**: 2025-10-14
**Version**: 1.0.0
