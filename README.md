# ⚡ OptiMSP Backend Architecture

The **OptiMSP Backend** is a high-performance, asynchronous microservice built to power the Intelligence Hub. It leverages modern Python capabilities to provide real-time MSP analytics, secure authentication, and AI-driven insights.

---

## 🏗️ Technical Architecture

This application follows a **Modular Layered Architecture** to ensure scalability and maintainability.

### **Core Stack**
| Component | Technology | Purpose |
|-----------|------------|---------|
| **Framework** | **FastAPI** | High-performance async web framework |
| **Runtime** | **Uvicorn** | ASGI server for production-grade concurrency |
| **Database** | **MongoDB / Motor** | Asynchronous NoSQL document storage |
| **Validation** | **Pydantic V2** | Data validation and settings management |
| **Auth** | **OAuth2 / JWT** | Stateless secure authentication |
| **AI Engine** | **Google Gemini** | Enterprise-grade LLM integration |

### **Directory Structure Explained**
```text
backend/
├── app/
│   ├── models/           # 📦 Pydantic Schemas (Data Transfer Objects)
│   │   ├── user.py       # User profile & auth schemas
│   │   └── dashboard.py  # Metrics & analytics schemas
│   │   
│   ├── routers/          # 🛣️ API Endpoints (Controllers)
│   │   ├── auth.py       # Login, Register, Profile management
│   │   ├── dashboard.py  # Real-time metrics endpoints
│   │   ├── chat.py       # AI Chatbot processing
│   │   ├── team.py       # Team member management
│   │   └── anomalies.py  # Anomaly detection system
│   │   
│   ├── services/         # 🧠 Business Logic Layer
│   │   ├── auth_service.py # Password hashing, Token generation
│   │   └── ai_service.py   # OpenAI prompts & context management
│   │   
│   ├── database/         # 💾 Database Layer
│   │   ├── connection.py # Async MongoDB client
│   │   └── collections.py# Collection name constants
│   │   
│   └── config.py         # ⚙️ Configuration management (Env vars)
│
├── seed_database.py      # 🌱 Database seeding script
└── main.py              # 🚀 Application entry point
```

---

## 🔧 Configuration Guide

The application uses `pydantic-settings` to manage configuration. Create a `.env` file in the `backend/` root.

### **Environment Variables**

| Variable | Description | Default / Example |
|----------|-------------|-------------------|
| **Server Config** | | |
| `PORT` | Port to run the server on | `8000` |
| `ENVIRONMENT` | deployment mode | `development` / `production` |
| **Database** | | |
| `MONGODB_URL` | MongoDB Connection String | `mongodb://localhost:27017` |
| `MONGODB_DATABASE`| Database Name | `optimsp_db` |
| **Security** | | |
| `SECRET_KEY` | Secret for signing JWTs | `openssl rand -hex 32` |
| `ALGORITHM` | Hashing algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime | `30` |
| **AI Integration** | | |
| `GEMINI_API_KEY` | Google Gemini API Key | `your-api-key` |
| `GEMINI_MODEL` | Gemini Model Name | `gemini-2.0-flash` |

---

## 📚 API Reference

The API is strictly typed and auto-documented. Below are the primary modules.

### **🔐 Authentication (`/api/auth`)**
| Method | Endpoint | Description | Auth Required |
|:---:|----------|-------------|:---:|
| `POST` | `/register` | Register a new MSP user/admin | ❌ |
| `POST` | `/login` | Authenticate & retrieve Access Token | ❌ |
| `GET` | `/me` | Get current user profile details | ✅ |
| `PUT` | `/me` | **Update User Profile** (Phone, Role, etc) | ✅ |

### **📊 Dashboard (`/api/dashboard`)**
| Method | Endpoint | Description |
|:---:|----------|-------------|
| `GET` | `/metrics` | Get high-level KPI cards (Revenue, Health) |
| `GET` | `/revenue` | Get historical revenue trend data |
| `GET` | `/services` | Service distribution breakdown |

### **👥 Team Management (`/api/team`)**
| Method | Endpoint | Description |
|:---:|----------|-------------|
| `GET` | `/` | List all team members with pagination |
| `POST` | `/` | Add a new team member |
| `PUT` | `/{id}` | Update member performance/status |

### **🚨 Anomalies (`/api/anomalies`)**
| Method | Endpoint | Description |
|:---:|----------|-------------|
| `GET` | `/` | List detected system anomalies |
| `POST` | `/{id}/resolve` | Mark an anomaly as resolved |

---

## 💻 Development Workflow

### **1. Setting Up Locally**
```bash
# Create Virtual Environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install Dependencies
pip install -r requirements.txt
```

### **2. Running the Server**
Use `uvicorn` with hot-reload enabled for rapid development.
```bash
uvicorn main:app --reload
```

### **3. Seeding Data**
Don't start empty! Use the seeder to populate realistic Indian MSP data.
```bash
python seed_database.py
```

### **4. Adding a New Endpoint**
1.  **Define Model**: Create the request/response schema in `app/models/`.
2.  **Create Router**: Add a new file in `app/routers/` (e.g., `reports.py`).
3.  **Implement Logic**: Write your async route handler.
4.  **Register Router**: Import and verify in `main.py`.

---

## 🧪 Testing
We use **Pytest** for testing.
```bash
pytest
```

## 📄 License
Internal Proprietary Software for OptiMSP.
