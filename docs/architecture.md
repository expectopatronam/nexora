# Nexora — System Architecture

## 1. Overview

Nexora is an AI-powered media generation and workflow orchestration platform.

The system follows a modular monorepo architecture with a **Next.js** frontend and an independently deployable **FastAPI** backend. The backend owns business logic, AI provider integrations, workflow orchestration, validation/evaluation, and persistence.

## 2. High-Level Architecture

> **Legend:** Solid arrows represent the core request/execution path; dashed arrows (`-.->`) represent planned asynchronous queue and worker infrastructure.

```mermaid
flowchart TB
    U["User"] --> FE["Next.js Frontend"]
    FE -->|HTTP / REST API| API["FastAPI Backend"]

    API --> AUTH["Authentication"]
    API --> ORCH["Workflow Orchestrator"]

    ORCH --> IMG["Image Generation"]
    ORCH --> AUD["Audio Processing"]
    ORCH --> VID["Video Generation"]

    IMG --> AI["External AI Providers"]
    AUD --> AI
    VID --> AI

    ORCH --> EVAL["Validation & Evaluation"]

    API --> DB[("PostgreSQL (planned)")]
    API --> STORAGE[("Object Storage (planned)")]

    ORCH -.-> QUEUE["Message Queue (planned)"]
    QUEUE -.-> WORKER["Background Workers (planned)"]
    WORKER -.-> AI
    WORKER -.-> STORAGE
    WORKER -.-> DB
```

## 3. Component Responsibilities

| Component | Responsibility |
|---|---|
| **Next.js Frontend** | Interactive UI for prompt authoring, workflow composition, job status tracking, and media playback/preview. |
| **FastAPI Backend** | REST API gateway, request validation, authentication, and service coordination. |
| **Workflow Orchestrator** | Coordinates multi-step media pipelines (e.g., image + audio → video), retries, and state transitions. |
| **Validation & Evaluation** | Enforces structured output schemas, guardrails, and automated quality checks on generated outputs. |
| **Background Workers** *(planned)* | Executes long-running generation tasks asynchronously via RabbitMQ and Celery. |
| **PostgreSQL** *(planned)* | Stores users, workflow definitions, job metadata, and evaluation results. |
| **Object Storage** *(planned)* | Stores generated binary media assets (images, audio, video) in AWS S3. |

## 4. Execution & Media Lifecycle

1. **Request Submission:** The frontend sends a generation or workflow request to the FastAPI backend.
2. **Validation & Dispatch:** The API validates inputs and hands the request to the Workflow Orchestrator (or enqueues a background job for long-running media tasks).
3. **Model Execution:** Media services invoke external AI providers with configured retry and failure-handling strategies.
4. **Evaluation & Storage:** Outputs pass through validation/evaluation checks; generated media assets are persisted to object storage and metadata is recorded in the database.
5. **Delivery:** The frontend retrieves job status and signed media URLs for display.

## 5. Key Architectural Decisions

- **Monorepo Layout:** Keeps frontend, backend, infrastructure, and documentation in one repository so API contracts and workflows evolve together atomically.
- **FastAPI for AI Services:** Leverages Python's AI/ML ecosystem, strong typing via Pydantic, and async I/O for provider integrations.
- **Asynchronous Workers for Media:** Image, audio, and video generation are high-latency operations; offloading them to a queue/worker tier prevents HTTP timeouts and enables horizontal scaling.
- **Object Storage for Media Assets:** Binary artifacts belong in S3-compatible object storage rather than the relational database.
