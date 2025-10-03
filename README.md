# E-Learning Platform Scaffold (React + FastAPI + PostgreSQL)

## 🚀 Features
- React + Tailwind frontend
- FastAPI backend with JWT authentication & roles (student/instructor/admin)
- PostgreSQL + SQLAlchemy + Alembic migrations
- Docker & docker-compose ready
- Can run manually without Docker

## 📦 Folder Structure
- `frontend/` → React app
- `backend/` → FastAPI app
- `db/` → Database migrations
- `docker-compose.yml` → Run full stack with one command

---

## 🐳 Run with Docker (recommended)
1. Install [Docker](https://www.docker.com/products/docker-desktop).
2. In project root, run:
   ```bash
   docker-compose up --build
   ```
3. Access:
   - Frontend → http://localhost:3000
   - Backend API → http://localhost:8000/docs
   - PostgreSQL → localhost:5432

---

## 🖥️ Run manually (without Docker)
### Backend
1. Install PostgreSQL locally and create a database `elearning`.
2. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

### Frontend
1. Install Node.js & npm.
2. Run:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
3. Access → http://localhost:5173

---

## 🔑 Default Roles
- Student → enroll, view courses
- Instructor → create/manage courses
- Admin → full access

