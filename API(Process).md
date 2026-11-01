8*** FastAPI ***

**Posts**
GET/posts/ ---> Get Post
POST/posts/ ---> Create Post
GET/posts/{id} ---> Get Post
PUT/posts/{id} ---> Update Post
DELETE/posts/{id} ---> Delete Post

**Users**
POST/users/ ---> Create User
GET/users/{id} ---> Get User

**Authentication**
POST/login ---> Login

**Vote**
POST/vote/ ---> Vote

**default**
GET/ ---> Root 

**Creation of virtual environment**
python3 -m venv <name> or py -3 -m venv <name>

**venv activation**
source venv/bin/activate

**1st Two Important things activation recheck before starting a project**
py -3 -m venv venv -> Its's create the virtual environment which isolated our required main or important python file
venv\Scripts\activate.bat -> This is used for actiavte the virtual environent and bot also .

**FastAPI (Installation)**
pip install fastapi[all]
pip freeze -> For see installation details 

**For start the server (Daily Workflow)**
1. Make sure you are in the project folder:
   `cd "E:\API DEVELPMENT\FASTAPI"`
2. Activate your virtual environment:
   `.\venv\Scripts\Activate.ps1`   *(PowerShell)*
   or `venv\Scripts\activate.bat` *(CMD)*
3. Start the server with Auto-Reload:
   `uvicorn main:app --reload`
   `uvicorn app.main:app --reload`
   *(Whenever you save changes in `main.py`, Uvicorn automatically reloads. You do NOT need to stop/start manually unless there's a fatal crash!)*

   If the main.py file is laced inside the app folder the command for statrting the surver or run the code is 
   `uvicorn app.main:app --reload` 

4. To stop the server: Press `Ctrl + C`
5. **Quick shortcut**: Run `.\run.bat` or `.\venv\Scripts\python -m uvicorn main:app --reload` directly without activating manually.

**HTTP GET vs POST Requests**

### 1. Overview
- **GET**: Used to **retrieve / read** data from the server. It should NOT alter or change data on the server (Safe & Idempotent).
- **POST**: Used to **send / submit** new data to the server (e.g., creating a new post, user sign up). It creates or updates state on the server.

---

### 2. Request Flow Diagrams

#### GET Request Flow (Retrieving Data):
```mermaid
sequenceDiagram
    autonumber
    actor Client as "Client (Browser / Postman)"
    participant Server as "FastAPI Server"
    participant DB as "Database"

    Client->>Server: GET /posts (Parameters in URL, No Body)
    Server->>DB: Query / Read records
    DB-->>Server: Return records
    Server-->>Client: 200 OK + JSON Response
```

#### POST Request Flow (Creating Data):
```mermaid
sequenceDiagram
    autonumber
    actor Client as "Client (Browser / Postman)"
    participant Server as "FastAPI Server"
    participant DB as "Database"

    Client->>Server: POST /posts with Request Body (JSON Data)
    Server->>Server: Validate payload (Pydantic Schema)
    Server->>DB: Insert new record
    DB-->>Server: Confirm saved (ID generated)
    Server-->>Client: 201 Created + New Record Details
```

---

### 3. Comparison Table: GET vs POST

| Feature | GET Request | POST Request |
| :--- | :--- | :--- |
| **Primary Purpose** | Retrieve / Fetch data | Submit / Create new data |
| **Request Body** | No body (Empty) | Yes (JSON, Form Data, Files) |
| **Data Parameters** | Sent in URL / Query string (`?id=1`) | Sent inside the HTTP Request Body |
| **Idempotent** | **Yes** (Multiple identical requests give same result without changing state) | **No** (Multiple identical requests create duplicate records) |
| **Browser Caching** | Yes (Can be cached) | No (Never cached by default) |
| **Browser History** | Saved in browser history & bookmarks | Never saved in browser history or bookmarks |
| **Data Size Limits** | Limited (Max URL length ~2048 chars) | No restriction (Can send large JSON, images, etc.) |
| **Security** | Lower (Data exposed in URL, browser history, server logs) | Higher (Data encapsulated in request body, encrypted over HTTPS) |

---

### 4. FastAPI Code Example

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Pydantic schema for POST body validation
class Post(BaseModel):
    title: str
    content: str

# GET: Read posts from server
@app.get("/posts")
def get_posts():
    return {"data": "List of all posts"}

# POST: Send data in request body to create a new post
@app.post("/posts")
def create_post(payload: Post):
    return {"message": "Post created successfully", "post": payload}
```

**THE REQUIRED THINGS**
POSTMAN 
POSTGRESQL

**Relational DB**
--> MYSQL
--> POSTGRESQL
--> ORACLE
--> SQL SERVER

**NoSQL**
--> MongoDB
--> DynamoDM
--> ORACLE
--> SQL SERVER

**PostgreSQL**
-->pip install psycopg2 [install for looint and work with python and postgresql]

**Sqlalchemy**
--> for installing sqlalchemy --> pip install sqlalchemy
--> for installing sqlalchemy-asyncio --> pip install sqlalchemy-asyncio
--> for installing sqlalchemy-asyncio --> pip install sqlalchemy-asyncio

**For Hashing and Security Purpose (Passlib & Bcrypt)**
--> `pip install "passlib[bcrypt]"`
--> `pip install bcrypt==4.0.1` *(Note: pinned to 4.0.1 because bcrypt >= 4.1.0 changed internal attributes used by passlib)*

### 1. Overview & Purpose
- **Never store plain text passwords** in the database.
- **Hashing** is a one-way irreversible cryptographic transformation.
- `bcrypt` automatically generates and appends salt to prevent rainbow table attacks.

---

### 2. Password Hashing & Verification Flow
```mermaid
sequenceDiagram
    autonumber
    actor Client as "User / Client"
    participant API as "FastAPI (/users)"
    participant Hash as "Passlib (bcrypt)"
    participant DB as "PostgreSQL DB"

    Note over Client, DB: 1. Registration Flow (Hashing)
    Client->>API: Send plain password ("password123")
    API->>Hash: pwd_context.hash("password123")
    Hash-->>API: Returns hash string ("$2b$12$e8x...")
    API->>DB: Save user with hashed password

    Note over Client, DB: 2. Login Flow (Verification)
    Client->>API: Send plain password ("password123")
    API->>DB: Fetch user by email
    DB-->>API: Returns user record with stored hash
    API->>Hash: pwd_context.verify("password123", stored_hash)
    Hash-->>API: True (Match) or False (Invalid)
    API-->>Client: 200 OK + JWT Token or 403 Forbidden
```

---

### 3. Utility Setup Structure (`app/utils.py`)
Create a reusable helper module for hashing and verification:

```python
from passlib.context import CryptContext

# Configure default hashing algorithm (bcrypt)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash(password: str) -> str:
    """Hash a plain text password"""
    return pwd_context.hash(password)

def verify(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against the stored hash"""
    return pwd_context.verify(plain_password, hashed_password)
```

---

### 4. Implementation in Endpoint (`app/main.py`)
```python
from . import utils

@app.post("/users", status_code=status.HTTP_201_CREATED, response_model=schemas.UsersOut)
def create_user(user: schemas.UsersCreate, db: Session = Depends(get_db)):
    # 1. Check if user already exists
    user_exists = db.query(models.User).filter(models.User.email == user.email).first()
    if user_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"User with email '{user.email}' already exists"
        )

    # 2. Hash the incoming plain password
    hashed_password = utils.hash(user.password)
    user.password = hashed_password

    # 3. Store user with hashed password
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
```

---

### 5. Quick Reference Summary Table
| Task | Function | Example Input | Example Output |
| :--- | :--- | :--- | :--- |
| **Hash password** | `pwd_context.hash(password)` | `"mypassword123"` | `"$2b$12$e8x...h9J"` |
| **Verify password** | `pwd_context.verify(plain, hash)` | `("mypassword123", "$2b$12$...")` | `True` / `False` |

---

**JWT Authentication & Token Handling (python-jose)**
--> `pip install python-jose[cryptography]`

### 1. Overview & Purpose
- **JWT (JSON Web Token)**: A compact, URL-safe means of representing claims between two parties.
- Used to keep users **authenticated** without storing session state on the server (Stateless Authentication).
- **`python-jose`**: The Python library used to **encode (create)**, **decode (read)**, and **verify** JWT tokens.
- **`[cryptography]` extra**: Provides the high-performance native cryptographic backend for encryption and signature verification.

---

### 2. Anatomy of a JWT Token
A JWT consists of 3 Base64URL-encoded parts separated by dots (`.`):
`Header.Payload.Signature`

1. **Header**: Specifies the token type (`JWT`) and the signing algorithm (e.g., `HS256`).
2. **Payload (Claims)**: Contains the data being transmitted (e.g., `user_id`, `exp` expiration timestamp).
3. **Signature**: Created by hashing `(Header + Payload)` with a private `SECRET_KEY`. Guarantees the token has not been tampered with.

---

### 3. JWT Authentication Flow
```mermaid
sequenceDiagram
    autonumber
    actor Client as "Client (Postman / Frontend)"
    participant API as "FastAPI (/login)"
    participant TokenHelper as "python-jose (oauth2.py)"
    participant Protected as "Protected Route (/posts)"

    Note over Client, TokenHelper: Step 1: Login & Token Generation
    Client->>API: POST /login (email, password)
    API->>API: Verify user credentials
    API->>TokenHelper: create_access_token(data={"user_id": user.id})
    TokenHelper->>TokenHelper: jwt.encode(payload, SECRET_KEY, algorithm=HS256)
    TokenHelper-->>API: Returns signed JWT string
    API-->>Client: 200 OK {"access_token": "eyJh...", "token_type": "bearer"}

    Note over Client, Protected: Step 2: Accessing Protected Routes
    Client->>Protected: GET /posts (Header: Authorization: Bearer eyJh...)
    Protected->>TokenHelper: verify_access_token(token)
    TokenHelper->>TokenHelper: jwt.decode(token, SECRET_KEY, algorithms=[HS256])
    TokenHelper-->>Protected: Returns payload / user_id
    Protected-->>Client: 200 OK + User's Posts Data
```

---

### 4. JWT Helper Setup (`app/oauth2.py`)
```python
from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from . import schemas, database, models

# URL endpoint where the client logs in to obtain a token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# 1. SECRET_KEY (Keep secret! In production store in .env)
# 2. ALGORITHM to sign the token
# 3. EXPIRATION_TIME for token validity
SECRET_KEY = "your_super_secret_key_here"  # e.g., openssl rand -hex 32
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    """Encodes and returns a signed JWT access token with an expiration time"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token: str, credentials_exception):
    """Decodes token, validates signature, and extracts user payload"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        id: str = payload.get("user_id")

        if id is None:
            raise credentials_exception
        token_data = schemas.TokenData(id=id)
    except JWTError:
        raise credentials_exception

    return token_data

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.get_db)):
    """Dependency that locks down routes, extracts and verifies current user"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    token_data = verify_access_token(token, credentials_exception)
    user = db.query(models.User).filter(models.User.id == token_data.id).first()
    return user
```

---

### 5. Implementation in Protected Routes
```python
# Protecting an endpoint: Simply add Depends(oauth2.get_current_user)
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_posts(
    post: schemas.PostCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(oauth2.get_current_user)
):
    # Only authenticated users can reach this code
    print(f"Post created by user ID: {current_user.id}")
    new_post = models.Post(owner_id=current_user.id, **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post
```

---

### 6. Quick Reference Summary Table
| Operation | Method / Syntax | Description |
| :--- | :--- | :--- |
| **Encode Token** | `jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)` | Creates a signed JWT string containing data & expiration |
| **Decode & Verify** | `jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])` | Verifies signature & expiration; unpacks payload |
| **Catch Token Errors** | `except JWTError:` | Catches invalid signatures, expired tokens, or tampered tokens |



