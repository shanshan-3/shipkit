# Architecture & Technical Design

- **Project:** `<project-name>`
- **Date:** `YYYY-MM-DD`
- **Status:** Draft | Approved

## 1. System Overview

```mermaid
flowchart LR
    Client["Client (Web / Mobile)"] --> API["API / Server"]
    API --> DB["Database"]
```

## 2. Stack & Key Dependencies

| Layer | Choice | Rationale |
|---|---|---|
| Frontend | `<framework>` | `<why>` |
| Styling / UI | `<library>` | `<why>` |
| Backend / API | `<runtime / framework>` | `<why>` |
| Database / Auth | `<db / auth>` | `<why>` |
| Testing | `<test runner>` | `<why>` |

## 3. Data Model

| Entity | Key Fields | Relationships / Ownership |
|---|---|---|
| `<Entity>` | `id`, `created_at`, ... | `<FK / RLS owner>` |

## 4. API / Interface Contracts

| Endpoint / Action | Method | Auth | Request | Response / Errors |
|---|---|---|---|---|
| `/api/<resource>` | `GET` | `<public / auth>` | `<params>` | `200`, `400`, `401`, `404` |

## 5. Security, Privacy & Failure Modes

- **Authentication & Authorization:** `<session / JWT / RLS policy>`
- **Input Validation:** `<boundary schema>`
- **Secrets Management:** `<env vars only, never committed>`
- **Key Failure Modes & Fallbacks:** `<offline, rate limit, upstream timeout>`

## 6. Technical Trade-offs (ADRs)

Record major choices in `docs/DECISIONS.md` and summarize here:
- **ADR-01:** `<choice>` over `<alternative>` because `<reason>`.
