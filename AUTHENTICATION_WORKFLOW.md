# Authentication Workflow - Login and Register

## Overview
This document describes the complete authentication workflow for both login and registration in the RAG Chatbot project.

---

## Architecture Overview

### Frontend (React)
- **Location**: `frontend/rag-ui/src/`
- **Key Files**:
  - `pages/Login.jsx` - Login/Register UI component
  - `api/auth.js` - Authentication API calls
  - `api/http.js` - HTTP wrapper with authentication headers
  - `store/authStore.js` - Zustand store for auth state (token, role, email)
  - `components/Guard.jsx` - Route protection component
  - `routes.jsx` - Route definitions with guards

### Backend (FastAPI)
- **Location**: `backend/`
- **Key Files**:
  - `api/auth_endpoints.py` - Login/Register endpoints
  - `core/security/jwt.py` - JWT token creation/verification
  - `core/security/password.py` - Password hashing utilities
  - `core/security/deps.py` - FastAPI dependencies for auth
  - `db/models.py` - User database model
  - `db/session.py` - Database session management
  - `core/config.py` - Configuration (JWT_SECRET, etc.)

---

## Registration Workflow

### 1. Frontend - User Interface (`Login.jsx`)

**Step 1.1: User Interaction**
- User clicks "Register" tab
- User fills in:
  - Email (required)
  - Password (required)
  - Confirm Password (required)

**Step 1.2: Client-Side Validation**
```javascript
// Password validation rules:
- Passwords must match
- At least one capital letter
- At least one special character (!@#$%^&*()_+-=[]{}|;:,.<>?)
- At least one number
```

**Step 1.3: API Call**
```javascript
// Location: Login.jsx (line 52)
await register(email, password, "user")
```

**Flow:**
```
Login.jsx → auth.js → http.js → Backend API
```

### 2. Frontend - API Layer

**Step 2.1: `auth.js`**
```javascript
// Location: frontend/rag-ui/src/api/auth.js
export const register = (email, password, role = "user") =>
  apiFetch("/api/v1/auth/register", { 
    method: "POST", 
    body: { email, password, role }
  });
```

**Step 2.2: `http.js`**
```javascript
// Location: frontend/rag-ui/src/api/http.js
// Makes POST request to /api/v1/auth/register
// Sends JSON body: { email, password, role }
// Handles errors and timeouts
```

### 3. Backend - API Endpoint (`auth_endpoints.py`)

**Step 3.1: Receive Request**
```python
# Location: backend/api/auth_endpoints.py (line 35)
@router.post("/register")
async def register(request: RegisterRequest, session=Depends(get_session))
```

**Step 3.2: Password Validation**
```python
# Validates password requirements:
- At least one uppercase letter
- At least one special character
- At least one number
# Also validates role is "user" or "admin"
```

**Step 3.3: Check Existing User**
```python
# Query database for existing email
existing_user = session.exec(select(User).where(User.email == request.email)).first()
if existing_user:
    raise HTTPException(status_code=400, detail="Email already registered")
```

**Step 3.4: Hash Password**
```python
# Using bcrypt (via passlib) with 2 rounds (for development speed)
# Note: Bcrypt has 72-byte limit, so password is truncated if needed
password_bytes = request.password.encode('utf-8')
if len(password_bytes) > 72:
    password_to_hash = password_bytes[:72].decode('utf-8', errors='ignore')
hashed_password = pwd_context.hash(password_to_hash)
```

**Step 3.5: Create User**
```python
new_user = User(
    email=request.email,
    hashed_password=hashed_password,
    role=request.role,  # "user" or "admin"
    is_active=True
)
session.add(new_user)
session.commit()
session.refresh(new_user)
```

**Step 3.6: Generate JWT Token**
```python
# Location: core/security/jwt.py
token = create_access_token(sub=new_user.email, role=new_user.role)
# Token contains: { "sub": email, "role": role, "exp": timestamp }
# Signed with JWT_SECRET from config
```

**Step 3.7: Return Response**
```python
return {
    "access_token": token,
    "token_type": "bearer",
    "role": new_user.role,
    "message": "Registration successful"
}
```

### 4. Frontend - Handle Response

**Step 4.1: Store Auth State**
```javascript
// Location: Login.jsx (line 57)
setAuth(res.access_token, res.role, email);
// Updates Zustand store: { token, role, email }
```

**Step 4.2: Navigate**
```javascript
// Location: Login.jsx (line 58)
navigate(res.role === "admin" ? "/admin" : "/");
// Admin users → /admin
// Regular users → / (chat page)
```

---

## Login Workflow

### 1. Frontend - User Interface (`Login.jsx`)

**Step 1.1: User Interaction**
- User clicks "Login" tab (or it's default)
- User fills in:
  - Email (required)
  - Password (required)

**Step 1.2: API Call**
```javascript
// Location: Login.jsx (line 54)
await login(email, password)
```

**Flow:**
```
Login.jsx → auth.js → http.js → Backend API
```

### 2. Frontend - API Layer

**Step 2.1: `auth.js`**
```javascript
// Location: frontend/rag-ui/src/api/auth.js
export const login = (email, password) =>
  apiFetch("/api/v1/auth/login", { 
    method: "POST", 
    body: { email, password }
  });
```

**Step 2.2: `http.js`**
```javascript
// Makes POST request to /api/v1/auth/login
// Sends JSON body: { email, password }
```

### 3. Backend - API Endpoint (`auth_endpoints.py`)

**Step 3.1: Receive Request**
```python
# Location: backend/api/auth_endpoints.py (line 91)
@router.post("/login")
async def login(request: LoginRequest, session=Depends(get_session))
```

**Step 3.2: Find User**
```python
user = session.exec(select(User).where(User.email == request.email)).first()
if not user or not user.is_active:
    raise HTTPException(status_code=401, detail="Invalid credentials")
```

**Step 3.3: Verify Password**
```python
# Truncate password if > 72 bytes (bcrypt limit)
password_bytes = request.password.encode('utf-8')
if len(password_bytes) > 72:
    password_to_verify = password_bytes[:72].decode('utf-8', errors='ignore')
else:
    password_to_verify = request.password

# Verify password hash
if not pwd_context.verify(password_to_verify, user.hashed_password):
    raise HTTPException(status_code=401, detail="Invalid credentials")
```

**Step 3.4: Generate JWT Token**
```python
token = create_access_token(sub=user.email, role=user.role)
```

**Step 3.5: Return Response**
```python
return {
    "access_token": token,
    "token_type": "bearer",
    "role": user.role
}
```

### 4. Frontend - Handle Response

**Step 4.1: Store Auth State**
```javascript
setAuth(res.access_token, res.role, email);
```

**Step 4.2: Navigate**
```javascript
navigate(res.role === "admin" ? "/admin" : "/");
```

---

## Authentication State Management

### Zustand Store (`authStore.js`)
```javascript
// Location: frontend/rag-ui/src/store/authStore.js
export const useAuth = create((set) => ({
  token: null,
  role: null,
  email: null,
  setAuth: (token, role, email) => set({ token, role, email }),
  clear: () => set({ token: null, role: null, email: null })
}));
```

**Usage:**
- Store persists during session (until page refresh or logout)
- Token is used for authenticated API requests
- Role determines route access

---

## Route Protection

### Guard Component (`Guard.jsx`)
```javascript
// Location: frontend/rag-ui/src/components/Guard.jsx
export default function Guard({ children, role="admin" }) {
  const { token, role: userRole } = useAuth();
  if (!token) return <Navigate to="/login" replace />;
  if (role && userRole !== role) return <Navigate to="/" replace />;
  return children;
}
```

**Routes (`routes.jsx`):**
```javascript
// Public routes
{ path: "/", element: <ChatPage/> }
{ path: "/login", element: <Login/> }

// Protected admin route
{
  path: "/admin",
  element: <Guard role="admin"><AdminLayout/></Guard>,
  children: [...]
}
```

**Protection Logic:**
1. No token → Redirect to `/login`
2. Token exists but wrong role → Redirect to `/`
3. Token exists and correct role → Render protected content

---

## Backend Authentication (Protected Endpoints)

### JWT Token Verification (`deps.py`)

**Step 1: Extract Token**
```python
# Location: backend/core/security/deps.py
def get_current_user(request: Request):
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing token")
    token = auth.split(" ", 1)[1]
```

**Step 2: Verify Token**
```python
    payload = verify_token(token)  # Verifies signature and expiration
    return {"email": payload["sub"], "role": payload["role"]}
```

**Step 3: Role Check**
```python
def require_role(role: str):
    def _dep(user = Depends(get_current_user)):
        if user["role"] != role:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user
    return _dep
```

**Usage in Endpoints:**
```python
@router.get("/admin/stats")
async def get_stats(user = Depends(require_role("admin"))):
    # Only accessible by admin users
    ...
```

---

## Database Schema

### User Model (`models.py`)
```python
# Location: backend/db/models.py
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    role: str = Field(default="user")  # "admin" | "user"
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
```

---

## Security Features

### Password Security
- **Hashing**: bcrypt (via passlib)
- **Rounds**: 2 (development) - should be 12+ in production
- **Length Limit**: 72 bytes (bcrypt limitation)

### JWT Security
- **Algorithm**: HS256
- **Secret**: From `JWT_SECRET` in config (should be strong in production)
- **Expiration**: 3600 seconds (1 hour) default
- **Payload**: `{ "sub": email, "role": role, "exp": timestamp }`

### Token Transmission
- **Method**: Bearer token in Authorization header
- **Format**: `Authorization: Bearer <token>`

---

## Error Handling

### Frontend Errors
- Network errors → "Cannot connect to server"
- Timeout errors → "Request timeout"
- API errors → Display error message from backend
- Validation errors → Show specific validation messages

### Backend Errors
- **400**: Bad request (validation errors, email already exists)
- **401**: Unauthorized (invalid credentials, missing/invalid token)
- **403**: Forbidden (wrong role)
- **500**: Internal server error

---

## API Endpoints Summary

### Registration
- **Endpoint**: `POST /api/v1/auth/register`
- **Request**: `{ "email": string, "password": string, "role": "user" | "admin" }`
- **Response**: `{ "access_token": string, "token_type": "bearer", "role": string }`

### Login
- **Endpoint**: `POST /api/v1/auth/login`
- **Request**: `{ "email": string, "password": string }`
- **Response**: `{ "access_token": string, "token_type": "bearer", "role": string }`

---

## Configuration

### Environment Variables
- `JWT_SECRET`: Secret key for signing JWT tokens (required in production)

### Database
- **Location**: `app.db` (SQLite)
- **Initialization**: Automatic on first request via `init_db()`

---

## Flow Diagrams

### Registration Flow
```
User → Login.jsx → auth.js → http.js → 
POST /api/v1/auth/register → 
Validate → Check Duplicate → Hash Password → 
Create User → Generate JWT → 
Return Token → Store in Zustand → Navigate
```

### Login Flow
```
User → Login.jsx → auth.js → http.js → 
POST /api/v1/auth/login → 
Find User → Verify Password → 
Generate JWT → 
Return Token → Store in Zustand → Navigate
```

### Protected Route Access Flow
```
User → Guard.jsx → Check Token → 
Check Role → 
Allowed → Render Component
Not Allowed → Redirect to /login or /
```

---

## Notes

1. **Development vs Production**:
   - Password hashing rounds: 2 (dev) → 12+ (prod)
   - JWT_SECRET: Should be strong and secure in production
   - Token expiration: Consider shorter expiry for production

2. **Password Requirements**:
   - At least one uppercase letter
   - At least one special character
   - At least one number
   - Validated on both frontend and backend

3. **Token Storage**:
   - Currently stored in memory (Zustand store)
   - Lost on page refresh
   - Consider localStorage/sessionStorage for persistence (with security considerations)

4. **Role-Based Access**:
   - Two roles: "user" and "admin"
   - Admin can access `/admin/*` routes
   - Users can access `/` (chat page)

