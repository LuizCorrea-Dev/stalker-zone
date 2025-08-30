# API Contracts & Backend Integration Plan

## Current Mock Data to Replace

### 1. Mock Server Rules (`mockServerRules`)
- **Location**: `/app/frontend/src/mock/mockData.js`
- **Data**: Server rules with sections, titles, descriptions, and rule lists
- **Backend Model**: `ServerRules` 
- **API Endpoint**: `GET /api/rules`

### 2. Mock Lore Content (`mockLoreContent`)
- **Location**: `/app/frontend/src/mock/mockData.js`
- **Data**: Zone history timeline with chapters, titles, and content
- **Backend Model**: `LoreChapter`
- **API Endpoint**: `GET /api/lore`

### 3. Mock Tips (`mockTips`)
- **Location**: `/app/frontend/src/mock/mockData.js`  
- **Data**: Survival tips with categories, authors, dates, content
- **Backend Model**: `SurvivalTip`
- **API Endpoints**: 
  - `GET /api/tips` - Get all tips with filtering
  - `POST /api/tips` - Create new tip
  - `GET /api/tips/categories` - Get available categories

### 4. Mock Community Data (`mockCommunityData`)
- **Location**: `/app/frontend/src/mock/mockData.js`
- **Data**: Discord info, member counts, forum posts
- **Backend Model**: `ForumPost`, `CommunityStats`
- **API Endpoints**:
  - `GET /api/community/stats` - Get member counts
  - `GET /api/community/posts` - Get forum posts
  - `POST /api/community/posts` - Create forum post

## Backend Models to Implement

### 1. ServerRules Model
```javascript
{
  id: String,
  title: String,
  subtitle: String,
  sections: [{
    id: Number,
    title: String, 
    description: String,
    rules: [String]
  }],
  createdAt: Date,
  updatedAt: Date
}
```

### 2. LoreChapter Model  
```javascript
{
  id: String,
  chapterId: Number,
  title: String,
  text: String,
  imageDescription: String,
  order: Number,
  createdAt: Date,
  updatedAt: Date
}
```

### 3. SurvivalTip Model
```javascript
{
  id: String,
  title: String,
  excerpt: String,
  content: String,
  thumbnail: String,
  author: String,
  date: Date,
  category: String,
  featured: Boolean,
  createdAt: Date,
  updatedAt: Date
}
```

### 4. ForumPost Model
```javascript
{
  id: String,
  title: String,
  author: String,
  replies: Number,
  lastActivity: Date,
  content: String,
  createdAt: Date,
  updatedAt: Date
}
```

### 5. CommunityStats Model
```javascript
{
  id: String,
  memberCount: String,
  onlineCount: String,
  discordLink: String,
  updatedAt: Date
}
```

## API Endpoints to Create

### Rules Endpoints
- `GET /api/rules` - Get server rules
- `PUT /api/rules` - Update server rules (admin only)

### Lore Endpoints  
- `GET /api/lore` - Get all lore chapters ordered by sequence
- `GET /api/lore/:id` - Get specific chapter
- `POST /api/lore` - Create new chapter (admin only)
- `PUT /api/lore/:id` - Update chapter (admin only)

### Tips Endpoints
- `GET /api/tips` - Get tips with optional category filter
- `GET /api/tips/:id` - Get specific tip
- `POST /api/tips` - Create new tip
- `GET /api/tips/categories` - Get available categories

### Community Endpoints
- `GET /api/community/stats` - Get community statistics
- `PUT /api/community/stats` - Update stats (admin only)
- `GET /api/community/posts` - Get forum posts
- `POST /api/community/posts` - Create new forum post
- `GET /api/community/posts/:id` - Get specific post

## Frontend Integration Changes

### 1. Replace Mock Imports
- Remove imports from `mockData.js` in all pages
- Add API service functions to handle HTTP requests
- Create `services/api.js` with axios calls

### 2. Add Loading States
- Add loading spinners/skeletons while data fetches
- Error handling for failed API calls
- Empty states when no data available

### 3. Create API Service Layer
```javascript
// services/api.js
const API_BASE = process.env.REACT_APP_BACKEND_URL + '/api';

export const rulesService = {
  getRules: () => axios.get(`${API_BASE}/rules`)
};

export const loreService = {
  getLore: () => axios.get(`${API_BASE}/lore`)
};

export const tipsService = {
  getTips: (category) => axios.get(`${API_BASE}/tips`, { params: { category } }),
  getCategories: () => axios.get(`${API_BASE}/tips/categories`)
};

export const communityService = {
  getStats: () => axios.get(`${API_BASE}/community/stats`),
  getPosts: () => axios.get(`${API_BASE}/community/posts`)
};
```

### 4. Update Component State Management
- Convert to useState/useEffect patterns
- Handle loading, data, and error states
- Implement real-time updates where needed

## Database Seeding

Create initial data seeding script to populate:
- Default server rules from current mock data
- Lore chapters in correct order
- Sample survival tips
- Community stats and forum posts

## Backend Implementation Order

1. **Create MongoDB models** with proper schemas
2. **Implement CRUD routes** for each endpoint  
3. **Add data seeding script** with current mock data
4. **Test all endpoints** with Postman/curl
5. **Update frontend** to use real APIs
6. **Remove mock data** and test full integration

## Error Handling & Validation

- Input validation on all POST/PUT endpoints
- Proper HTTP status codes (200, 201, 400, 404, 500)
- Structured error responses for frontend
- Rate limiting on create endpoints
- Data sanitization for user inputs