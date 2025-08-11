# 🛍️ Real-Time E-Commerce Analytics Platform

A **full-stack**, **real-time analytics** platform for e-commerce, built with **FastAPI**, **React**, **PostgreSQL**, **Redis**, and **Kafka** — fully containerized with Docker Compose.

## 📖 Overview
This project is a **real-time e-commerce analytics platform** designed to track, process, and visualize live customer interactions, orders, and inventory updates.  
It integrates **FastAPI** for backend APIs, **React** for the frontend dashboard, **PostgreSQL** for persistent data storage, **Redis** for fast caching, and **Kafka** for streaming event processing — all running in a fully containerized **Docker Compose** environment.


---

## 🚀 Features
- **Backend** – FastAPI + SQLAlchemy for high-performance REST APIs
- **Frontend** – React for a responsive, modern UI
- **Database** – PostgreSQL for persistent, relational storage
- **Cache & Queues** – Redis for caching and background processing
- **Event Streaming** – Kafka for real-time event-driven data pipelines
- **Containerized** – Seamless multi-service orchestration with Docker Compose
- **Scalable** – Modular structure for future features like authentication, dashboards, and WebSockets

---

## 📂 Project Structure
```plaintext
ecommerce-analytics/
├── backend/                 # FastAPI backend code
│   ├── app/                  # Main app code
│   │   ├── api/              # Route handlers
│   │   ├── core/             # App configuration & startup
│   │   ├── models/           # Database models (SQLAlchemy)
│   │   ├── services/         # Business logic, Kafka/Redis services
│   │   └── __init__.py
│   ├── tests/                # Unit & integration tests
│   ├── requirements.txt      # Python dependencies
│   ├── Dockerfile
│   └── .env                  # Environment variables (local dev)
│
├── frontend/                 # React frontend code
│   ├── public/
│   ├── src/                  # React components, pages
│   ├── Dockerfile
│   └── .dockerignore
│
├── docker/                   # Helper scripts/config files
├── docker-compose.yml         # Multi-container orchestration
├── setup.py                   # Local scaffolding/setup script
├── .gitignore
└── README.md
🛠️ Getting Started
1️⃣ Clone the repository

git clone https://github.com/<your-username>/ecommerce-analytics.git
cd ecommerce-analytics
2️⃣ Run with Docker Compose

docker compose up --build
Backend → http://localhost:8000
Frontend → http://localhost:3000

⚙️ Environment Variables
Backend .env


# Database
DATABASE_URL=postgresql://user:password@postgres:5432/ecommerce_analytics

# Redis
REDIS_URL=redis://redis:6379

# Kafka
KAFKA_BOOTSTRAP_SERVERS=kafka:29092

# API
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
📡 API Endpoints (Sample)
Method	Endpoint	Description
GET	/health	Health check

🧪 Running Tests
Inside the backend container:


docker compose exec backend pytest
Or locally (if venv is set up):


pytest
🖥️ Architecture Overview


flowchart LR
    subgraph Frontend[Frontend - React]
    end

    subgraph Backend[Backend - FastAPI]
    end

    subgraph DB[PostgreSQL]
    end

    subgraph Cache[Redis]
    end

    subgraph Stream[Kafka + Zookeeper]
    end

    Frontend -->|HTTP REST API| Backend
    Backend -->|Queries| DB
    Backend -->|Cache/Session| Cache
    Backend -->|Produce Events| Stream
    Stream -->|Consume Events| Backend
📌 Roadmap
 Add authentication (JWT)

 Create Kafka consumer for order events

 Build analytics dashboard

 Add WebSocket support for live updates

 CI/CD pipeline with GitHub Actions

🤝 Contributing
Fork the project

Create a feature branch:


git checkout -b feature/my-feature
Commit your changes:


git commit -m 'Add my feature'
Push to your branch:


git push origin feature/my-feature
Open a Pull Request

👤 Author
Srujit Varasala
📧 Email: srujit.v@gmail.com
💼 LinkedIn: linkedin.com/in/srujitvarasala
💻 GitHub: github.com/srujit12091997
🌐 Portfolio: srujitportfolio.netlify.app