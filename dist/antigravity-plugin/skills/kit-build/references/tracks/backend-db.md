# Track: Backend & DB

Active when `tracks.backend` is `true` in `.shipkit/state.json`. Covers API design, authentication, authorization, and Postgres/Supabase database engineering.

## Recommended skills (load if installed)

Candidates, not a checklist: load at most 3 in total, counting stage and track skills together.

- **Stage 01 (Spec):** `api-design-principles`, `domain-modeling`, `codebase-design`, `supabase-postgres-best-practices`
- **Stage 02 (Design):** `api-design-principles` (error payload contracts matching UI error states)
- **Stage 03 (Build & Polish):** `supabase-postgres-best-practices`, `tdd`, `owasp-security`, `security-best-practices`, `setup-ts-deep-modules` *(manual-only: suggest to the user)*
- **Stage 04 (Verify & Ship):** `owasp-security`, `security-best-practices`, `ponytail-review`, `diagnosing-bugs`

## Stage additions

### Stage 01 — Spec Planning
- Document entities, relationships, ownership boundaries, and API endpoints in `docs/01-spec/architecture.md`.
- Specify auth strategy (session/JWT/OAuth), authorization rules (RBAC / Row-Level Security), and rate limits up front.

### Stage 02 — Design
- Align API error codes and validation schemas with UI error states so forms and views display clear, actionable messages.

### Stage 03 — Build & Iterate
- Follow `supabase-postgres-best-practices` for every migration, index, foreign key, trigger, and RLS policy.
- Validate all untrusted inputs at boundaries; parameterize queries; keep secrets strictly in server-side env vars.
- Write tests for happy paths, unauthorized access (401/403), invalid payloads (400/422), and edge cases.

### Stage 04 — Verify & Ship
- Run an OWASP security review (`owasp-security`): verify RLS/tenant isolation, auth checks on every mutating route, CORS/CSRF settings, secret scanning, and dependency vulnerabilities.
- **Release:** verify database migrations have a documented backup and rollback strategy in `docs/04-verify/release-checklist.md`.
- Keep staging and production databases strictly separated.
