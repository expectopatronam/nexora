# Nexora

**Create. Orchestrate. Evaluate. Evolve.**

Nexora is an AI-powered media generation and workflow orchestration platform designed to bring image, audio, and video generation into a unified application.

Beyond integrating AI models, Nexora focuses on building reliable, observable, and extensible AI workflows through orchestration, validation, evaluation, and continuous improvement.

## Vision

Build a platform that goes beyond individual AI API calls and demonstrates how production-grade AI systems are designed, orchestrated, evaluated, and operated.

## Core Capabilities

The platform is planned around three primary media workflows:

- **Image Generation** — Generate images using AI models and configurable prompts.
- **Audio Processing** — Support audio uploads, transcription, text-to-speech, and audio processing.
- **Video Generation** — Orchestrate image, audio, and video generation into end-to-end workflows.

### AI Engineering Focus

Nexora also explores the engineering practices required to make AI applications production-ready:

- AI workflow orchestration and state management
- Structured outputs, validation, and guardrails
- Tool execution and provider integrations
- Retry strategies and failure handling
- AI evaluation and quality measurement
- Monitoring, tracing, and observability
- User feedback and continuous improvement

## Architecture

Nexora follows a monorepo structure with independently deployable frontend and backend applications.

```text
nexora/
├── backend/          # Python + FastAPI API and orchestration services
├── frontend/         # Next.js + React + TypeScript web application
├── docs/             # Architecture and technical documentation
├── infrastructure/   # Deployment and infrastructure configuration
├── .editorconfig
├── .gitignore
└── README.md
```

```mermaid
flowchart LR
    Client["Next.js Client"] --> API["FastAPI Gateway"]
    API --> Orch["Workflow Orchestrator"]
    Orch --> Img["Image Generation"]
    Orch --> Audio["Audio Processing"]
    Orch --> Video["Video Generation"]
    Orch --> Eval["Validation & Evaluation"]
```

### Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js, React, TypeScript |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| ASGI Server | Uvicorn |
| Python Tooling | uv |
| Testing | Pytest |
| Code Quality | Ruff |
| Database (planned) | PostgreSQL |
| Object Storage (planned) | AWS S3 |
| Cache and State (planned) | Redis |
| Background Processing (planned) | RabbitMQ, Celery |
| Containerization (planned) | Docker |
| Deployment (planned) | AWS, Nginx |

## Getting Started

### Prerequisites

- Node.js and npm
- Python 3.14+
- uv

### 1. Clone the repository

```bash
git clone <repository-url>
cd nexora
```

### 2. Start the backend

```bash
cd backend

uv sync
uv run uvicorn app.main:app --reload
```

Backend runs at:

- API: http://127.0.0.1:8000
- Swagger documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

### 3. Start the frontend

In another terminal:

```bash
cd frontend

npm install
npm run dev
```

Frontend runs at:

http://localhost:3000

## Development

### Backend

```bash
cd backend

# Run tests
uv run pytest

# Check lints
uv run ruff check .

# Format code
uv run ruff format .
```

### Frontend

```bash
cd frontend

# Check lints
npm run lint

# Verify production build
npm run build
```

## Engineering Principles

Nexora is developed with an emphasis on:

- **Modularity:** Keep frontend, backend, and infrastructure independently manageable.
- **Reliability:** Validate inputs, handle failures, and design predictable workflows.
- **Observability:** Make system behavior, performance, and failures measurable.
- **Evaluation:** Measure AI output quality instead of relying solely on subjective results.
- **Scalability:** Introduce asynchronous processing and distributed infrastructure when required.
- **Maintainability:** Prefer clear interfaces, automated tests, and consistent code quality.

## Project Status

**Early development — Foundation phase**

Current progress:

- [x] Monorepo initialized
- [x] Next.js frontend scaffolded
- [x] FastAPI backend scaffolded
- [x] Python dependency management with uv
- [x] Initial health endpoint
- [x] Initial backend test

Upcoming milestones:

- [ ] Complete project foundation and initial CI
- [ ] Establish frontend-backend communication
- [ ] Implement image generation workflow
- [ ] Implement audio processing workflow
- [ ] Implement video generation workflow
- [ ] Introduce workflow orchestration and evaluations
- [ ] Add persistence, storage, and background processing
- [ ] Implement monitoring and deployment

## License

License not yet specified.
