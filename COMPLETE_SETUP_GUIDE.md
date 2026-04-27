# 🚀 Vision Patrol - Complete PostgreSQL Setup Guide

**Status**: ✅ Full PostgreSQL + Express backend ready for production

---

## 📋 What You Have Now

✅ **Independent Backend** - No Supabase dependency  
✅ **Secure Authentication** - JWT + password hashing + refresh tokens  
✅ **PostgreSQL Database** - Full control, local or cloud  
✅ **Gemini API Integration** - ANPR + violation detection  
✅ **Rate Limiting** - Protect against brute force attacks  
✅ **File Upload Handling** - Secure image validation  
✅ **Email Support** - Password reset, verification  
✅ **Production Ready** - Error handling, logging, security  

---

## ⚡ 5-Minute Quick Start

### 1. Install PostgreSQL
```bash
# Download: https://www.postgresql.org/download/windows/
# Run installer, remember your postgres password (e.g., "postgres")
```

### 2. Create Database
```bash
psql -U postgres -h localhost
CREATE DATABASE vision_patrol;
\q
```

### 3. Setup Backend
```bash
cd backend
npm install

# Copy environment template
cp .env.example .env

# Edit .env and set: DB_PASSWORD=your_postgres_password
# Generate JWT secrets (any random string):
#   JWT_SECRET=abc123xyz456def789
#   JWT_REFRESH_SECRET=xyz789abc456def123
```

### 4. Run Migrations
```bash
npm run migrate
# Output: ✓ Database schema created successfully
```

### 5. Start Backend
```bash
npm run dev
# Output: ✓ Server running on http://localhost:3000
```

### 6. Start Frontend (new terminal)
```bash
cd ../
npm run dev
# Output: ✓ Frontend on http://localhost:5173
```

### 7. Test It!
- Visit http://localhost:5173
- Create account with: test@example.com / TestPassword@123
- Upload traffic image
- See violation analysis!

---

## 📁 Project Structure

```
vision-patrol/
│
├── backend/                           # 🆕 NEW - Express + PostgreSQL
│   ├── server.js                      # Main app entry
│   ├── db.js                          # Connection pool
│   ├── package.json                   # npm dependencies
│   ├── .env.example                   # Configuration template
│   │
│   ├── middleware/
│   │   └── auth.js                    # JWT verification
│   │
│   ├── routes/
│   │   ├── auth.js                    # Signup/Signin/Reset
│   │   └── violations.js              # Upload/List/Update
│   │
│   ├── utils/
│   │   └── security.js                # Hashing, validation
│   │
│   ├── schemas/
│   │   └── vision_patrol_db.sql       # Database schema
│   │
│   └── scripts/
│       └── migrate.js                 # Schema runner
│
├── src/                               # Frontend (existing)
│   ├── contexts/
│   │   └── AuthContext.tsx            # 🔄 UPDATED - Uses API client
│   ├── integrations/
│   │   └── api/
│   │       └── client.ts              # 🆕 NEW - API communication
│   └── ...
│
├── .env.local                         # 🔄 UPDATED - API URL
├── POSTGRESQL_MIGRATION_GUIDE.md      # 📖 Complete guide
├── POSTGRESQL_MIGRATION_CHECKLIST.md  # ✅ Step-by-step
├── test-postgresql-backend.js         # 🧪 Verification script
└── ...
```

---

## 🔐 Security Features

### Authentication
| Feature | Details |
|---------|---------|
| Password Hashing | bcryptjs with 12 rounds |
| Password Strength | Uppercase + Lowercase + Number + Special char |
| Token Storage | SHA256 hashed (never plain text) |
| Token Expiry  | Access: 15min, Refresh: 7 days |
| Token Revocation | Automatic on logout/password reset |
| Rate Limiting | 5 auth attempts per 15 minutes |

### Database
| Feature | Details |
|---------|---------|
| Connection Pooling | Max 20 connections |
| Indexes | On email, status, created_at, etc. |
| Triggers | Auto-update timestamps |
| Encryption | Passwords hashed, tokens hashed |
| Validation | Input sanitization on all endpoints |

### API
| Feature | Details |
|---------|---------|
| CORS | Limited to frontend domain |
| File Validation | Type checking (JPEG/PNG/WEBP only) |
| File Size | Max 20MB per upload |
| JWT Verification | Required on protected routes |
| Error Messages | Don't leak sensitive info |

---

## 📡 API Endpoints

### Authentication (`/api/auth`)
```javascript
// Create Account
POST /auth/signup
{
  "email": "user@example.com",
  "password": "SecurePass@123",
  "fullName": "User Name"
}
// Returns: { user, accessToken, refreshToken }

// Login
POST /auth/signin
{
  "email": "user@example.com",
  "password": "SecurePass@123"
}
// Returns: { user, accessToken, refreshToken }

// Refresh Token (auto-used by frontend)
POST /auth/refresh-token
{
  "refreshToken": "eyJhbGc..."
}
// Returns: { accessToken }

// Request Password Reset
POST /auth/forgot-password
{
  "email": "user@example.com"
}
// Returns: { message }

// Reset Password (with token from email)
POST /auth/reset-password
{
  "token": "reset-token-from-email",
  "newPassword": "NewPass@123"
}
// Returns: { message }

// Get Profile (Protected - requires accessToken)
GET /auth/profile
Header: Authorization: Bearer <accessToken>
// Returns: { user }

// Logout
POST /auth/logout
Header: Authorization: Bearer <accessToken>
// Returns: { message }
```

### Violations (`/api/violations`)
```javascript
// Upload & Analyze Image (Protected)
POST /violations/upload
FormData:
  - file: <image file>
  - location: "Main Street"
Header: Authorization: Bearer <accessToken>
// Returns: { violation, vehicleNumber, violations[], severity }

// List Violations (Protected)
GET /violations?page=1&limit=20&status=pending&severity=high
Header: Authorization: Bearer <accessToken>
// Returns: { violations[], pagination }

// Get Violation Details (Protected)
GET /violations/:id
Header: Authorization: Bearer <accessToken>
// Returns: { violation }

// Update Status (Admin Only)
PATCH /violations/:id/status
{
  "status": "verified"
}
Header: Authorization: Bearer <adminToken>
// Returns: { violation }
```

### Utilities
```javascript
// Health Check (no auth)
GET /health
// Returns: { status: "ok" }

// Database Status (no auth)
GET /db/status
// Returns: { status: "connected", timestamp }
```

---

## 🧪 Testing the Backend

### Using curl:
```bash
# Test health
curl http://localhost:3000/api/health

# Signup
curl -X POST http://localhost:3000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "email":"test@test.com",
    "password":"MyPass@1234",
    "fullName":"Test User"
  }'

# Signin
curl -X POST http://localhost:3000/api/auth/signin \
  -H "Content-Type: application/json" \
  -d '{
    "email":"test@test.com",
    "password":"MyPass@1234"
  }'

# Get Profile (replace TOKEN with real token)
curl http://localhost:3000/api/auth/profile \
  -H "Authorization: Bearer TOKEN"
```

### Using Test Script:
```bash
# Run automated tests
node test-postgresql-backend.js

# Checks:
# ✓ Backend server running
# ✓ PostgreSQL connected
# ✓ Signup works
# ✓ Signin works
# ✓ Token refresh works
# ✓ Profile retrieval works
# ✓ Rate limiting active
# ✓ Password validation works
# ✓ CORS configured
```

---

## 🐛 Troubleshooting

### Backend Won't Start
```
Error: connect ECONNREFUSED
→ PostgreSQL not running
→ Start: pg_ctl -D "C:\Program Files\PostgreSQL\data" start
→ Or use: pgAdmin GUI
```

### Database Connection Error
```
Error: password authentication failed
→ DB_PASSWORD in backend/.env incorrect
→ Check PostgreSQL password set during installation
→ Reset: psql -U postgres -c "ALTER USER postgres PASSWORD 'newpass';"
```

### Signup Password Rejected
```
Error: password must contain uppercase, lowercase, number, special char
→ Example valid: MyPassword@123
→ Not valid: password123
```

### File Upload Fails
```
Error: Invalid file type / File size exceeds limit
→ Use: JPG, PNG, or WEBP files
→ Max size: 20MB
→ Check: GEMINI_API_KEY in backend/.env
```

### Generating JWT Secrets
```bash
# On Windows PowerShell:
[System.Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes((Get-Random -SetSeed (Get-Random) -Count 32 | ForEach-Object {[char]$_} | Join-String)))

# Or simpler:
# Use: openssl rand -hex 32
# Or just: abc123xyz789def456
```

---

## 📊 Database Schema

### users
```sql
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email VARCHAR(255) UNIQUE,
  password_hash VARCHAR(255),  -- bcryptjs hashed
  full_name VARCHAR(255),
  role VARCHAR(50) DEFAULT 'user',
  is_verified BOOLEAN DEFAULT false,
  created_at TIMESTAMP DEFAULT NOW()
)
```

### refresh_tokens
```sql
CREATE TABLE refresh_tokens (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  token_hash VARCHAR(255),     -- SHA256 hashed
  expires_at TIMESTAMP,
  revoked_at TIMESTAMP
)
```

### violations
```sql
CREATE TABLE violations (
  id UUID PRIMARY KEY,
  vehicle_number VARCHAR(50),
  violation_type VARCHAR(100),
  location VARCHAR(255),
  description TEXT,
  severity VARCHAR(20),        -- low/medium/high
  status VARCHAR(50),          -- pending/verified/resolved
  image_storage_path VARCHAR(255),
  detected_by_user_id UUID REFERENCES users(id),
  additional_info JSONB,       -- Gemini analysis result
  confidence_score DECIMAL(3,2),
  created_at TIMESTAMP DEFAULT NOW()
)
```

---

## 🌐 Frontend to Backend Communication

### How Authentication Works:
```
1. User fills signup form
2. Frontend calls: apiClient.signup(email, password, name)
3. API Client → POST /api/auth/signup
4. Backend → Validates → Hashes password → Create user
5. Backend returns: { accessToken, refreshToken }
6. API Client saves tokens to localStorage
7. AuthContext updates user state
8. Frontend navigates to dashboard

On Every Request:
1. API Client adds: Authorization: Bearer <accessToken>
2. Backend verifies JWT token
3. If expired: frontend auto-refreshes using refreshToken
4. If both expired: user redirected to login
```

### How Violation Upload Works:
```
1. User uploads image from UploadPage
2. Frontend creates FormData with image + location
3. API Client → POST /api/violations/upload
4. Backend receives image
5. Converts to Base64
6. Calls Gemini API for analysis
7. Stores result in PostgreSQL
8. Returns: { violation_id, analysis_result }
9. Frontend displays in Dashboard
```

---

## 🚀 Production Deployment

### Before Going Live
- [ ] Change JWT_SECRET and JWT_REFRESH_SECRET to random strings
- [ ] Configure real email service (Gmail/SendGrid)
- [ ] Use managed PostgreSQL (AWS RDS/Railway)
- [ ] Set NODE_ENV=production
- [ ] Enable HTTPS
- [ ] Configure CORS to production domain
- [ ] Setup database backups
- [ ] Configure monitoring/logging
- [ ] Load test with Apache Bench or artillery

### Deployment Platforms
```
Backend:
  - Railway (recommended, free tier available)
  - Heroku
  - AWS EC2
  - DigitalOcean
  - Fly.io

PostgreSQL:
  - Railway (included)
  - AWS RDS
  - Digital Ocean Managed DB
  - Supabase (PostgreSQL only, not auth)
  - Railway PostgreSQL

Frontend:
  - Vercel
  - Netlify
  - GitHub Pages
  - AWS S3 + CloudFront
```

---

## ✅ Verification Checklist

Before considering deployment ready:

- [ ] Backend starts without errors: `npm run dev`
- [ ] Database migrations run successfully: `npm run migrate`  
- [ ] Health check passes: `curl http://localhost:3000/api/health`
- [ ] Can signup with valid password
- [ ] Can signin with correct credentials
- [ ] Can refresh token (auto-works)
- [ ] Password reset email flow works
- [ ] Can upload image and see analysis
- [ ] Rate limiting blocks rapid requests
- [ ] Invalid tokens rejected (401 errors)
- [ ] CORS allows frontend requests
- [ ] File validation works (no oversize files)
- [ ] Database stores data persistently
- [ ] Test script: `node test-postgresql-backend.js` passes

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `POSTGRESQL_MIGRATION_GUIDE.md` | Complete API + setup guide |
| `POSTGRESQL_MIGRATION_CHECKLIST.md` | Step-by-step instructions |
| `test-postgresql-backend.js` | Automated verification |
| `backend/.env.example` | Configuration template |
| `backend/schemas/vision_patrol_db.sql` | SQL schema |

---

## 🆘 Getting Help

### Check These Files First:
1. `POSTGRESQL_MIGRATION_CHECKLIST.md` - Step-by-step setup
2. `POSTGRESQL_MIGRATION_GUIDE.md` - Full documentation
3. Backend console logs: Check for error messages
4. Database logs: `psql -U postgres -d vision_patrol`

### Common Commands:
```bash
# Check if PostgreSQL is running
pg_ctl -D "C:\Program Files\PostgreSQL\data" status

# Start PostgreSQL
pg_ctl -D "C:\Program Files\PostgreSQL\data" start

# Stop PostgreSQL
pg_ctl -D "C:\Program Files\PostgreSQL\data" stop

# Connect to database
psql -U postgres -d vision_patrol

# Run migrations again
cd backend && npm run migrate

# Restart backend
npm run dev

# Test API
node test-postgresql-backend.js
```

---

## 🎉 You're Ready!

Your Vision Patrol system is now:
- ✅ Independent from Supabase
- ✅ Fully self-hosted
- ✅ Secure with modern practices
- ✅ Production-ready
- ✅ Scalable to thousands of users

**Next Step**: Start with the checklist file → `POSTGRESQL_MIGRATION_CHECKLIST.md`

Good luck! 🚀
