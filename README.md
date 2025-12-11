# AI Workflow Engine

A lightweight, purely backend-based AI agent workflow engine built with FastAPI and Python. This system allows for the definition of nodes, edges, and conditional logic (loops/branches) to execute agentic workflows.

## Features
 Dynamic Graph Creation: Define nodes and edges via JSON API.
 State Management: Shared dictionary state passed immutably between nodes.
 Conditional Routing: Supports branching and looping (e.g., "retry until quality > 80").
 Tool Registry: Decoupled function logic from the execution engine.

## Setup & Run

1.  Install Dependencies:
    ```bash
    pip install fastapi uvicorn
    ```

2.  Start Server:
    ```bash
    uvicorn app.main:app --reload
    ```

3.  Test via UI:
    Open `http://127.0.0.1:8000/docs`.

## Example Workflow (Code Review Agent)
This engine implements a "Code Review" workflow that:
1.  Extracts functions.
2.  Checks complexity (simulated).
3.  If quality is low, it enters a Self-Correction Loop to suggest improvements.
4.  Loops until quality meets the threshold.

## Future Improvements
 Persistence: Use SQLite/PostgreSQL to persist graph definitions and run history (currently in-memory).
 Async Execution: Offload long-running nodes to background workers (Celery/Redis).
 Observability: WebSocket endpoint for real-time log streaming.