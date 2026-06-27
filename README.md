# Algorithmic Trading Automation Platform

This is the enterprise-grade automated algorithmic trading platform.

## Infrastructure
- **Backend:** FastAPI, PostgreSQL, Redis, Celery
- **Frontend:** Next.js (App Router), TailwindCSS, shadcn/ui
- **Orchestration:** Docker Compose

## Quick Start (Development)

1. Clone the repository.
2. Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```
3. Run the development environment using Docker Compose:
   ```bash
   docker-compose up -d --build
   ```
4. Access the applications:
   - Frontend: http://localhost:3000
   - Backend API Docs: http://localhost:8000/docs
