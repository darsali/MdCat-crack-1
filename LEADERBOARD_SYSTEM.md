# Dynamic Leaderboard System

## Overview
The Weekly Champions leaderboard is now dynamic and will automatically populate with real user performance data.

## Current State
- **Initial State**: Empty (0 members)
- **Display**: Shows "No champions yet!" message when empty
- **Medals**: 🥇 Gold, 🥈 Silver, 🥉 Bronze for top 3 positions

## How It Works

### 1. Points Calculation System
```typescript
Points = (Correct Answers × 10) + (Study Streak × 5) + (Mock Exams × 50)
```

### 2. Auto-Ranking Algorithm
- Users are automatically sorted by total points (descending order)
- Top 5 performers are displayed
- Ranks are dynamically assigned (1-5)
- Medal colors are assigned:
  - Rank 1: Gold background (`bg-yellow-500`)
  - Rank 2: Silver background (`bg-gray-400`)
  - Rank 3: Bronze background (`bg-orange-500`)

### 3. Data Structure
```typescript
{
  rank: number,          // Position (1-5)
  name: string,          // User's full name
  points: number,        // Total calculated points
  avatar: string,        // First letter of name
  color1: string,        // Medal background color
  color2: string         // Avatar background color (random)
}
```

## Implementation Guide

### Frontend (Current Implementation)
```typescript
// State management
const [leaderboard, setLeaderboard] = useState([]);

// Update function (call after test completion)
updateLeaderboard(userName: string, userPoints: number)
```

### Backend Integration (TODO)

#### Required API Endpoints:
1. **GET /api/leaderboard/weekly**
   - Fetches top 5 performers of the current week
   - Returns: `Array<LeaderboardEntry>`

2. **POST /api/leaderboard/update**
   - Updates user's points after test completion
   - Body: `{ userId, testScore, accuracy, timeTaken }`

#### Database Schema:
```sql
CREATE TABLE user_performance (
  id SERIAL PRIMARY KEY,
  user_id INT NOT NULL,
  user_name VARCHAR(255),
  correct_answers INT DEFAULT 0,
  total_questions INT DEFAULT 0,
  study_streak INT DEFAULT 0,
  mock_exams_completed INT DEFAULT 0,
  total_points INT GENERATED ALWAYS AS 
    (correct_answers * 10 + study_streak * 5 + mock_exams_completed * 50) STORED,
  week_start DATE,
  week_end DATE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### Integration Steps:
1. Set up backend API with Express/Node.js or your preferred framework
2. Create database tables for user performance tracking
3. Implement points calculation logic in backend
4. Connect frontend to API endpoints
5. Add real-time updates using WebSockets (optional)

## Testing
To test the current implementation:
```typescript
// Add test users to leaderboard
updateLeaderboard("John Doe", 850);
updateLeaderboard("Jane Smith", 920);
updateLeaderboard("Ali Ahmed", 780);
```

## Future Enhancements
- [ ] Weekly reset automation
- [ ] User profile integration
- [ ] Historical rankings view
- [ ] Achievement badges
- [ ] Real-time updates
- [ ] Social sharing features
- [ ] Monthly/Yearly leaderboards

## Current Features
✅ Empty state display
✅ Dynamic sorting by points
✅ Auto-ranking (top 5)
✅ Medal icons for top 3
✅ Responsive design
✅ Avatar generation from names

---
**Status**: Ready for backend integration
**Last Updated**: 2025-10-14
