# AI Customer Support Resolution Agent

## 1. Problem

Companies receive many customer support requests.

The goal of this project is to automatically understand requests, search company knowledge, check customer/order information, and provide a useful response.

---

## 2. Architecture

```text
User
 ↓
FastAPI
 ↓
AI Agent
 ├── RAG / Chroma
 ├── PostgreSQL
 └── Tools
      ↓
Final Response