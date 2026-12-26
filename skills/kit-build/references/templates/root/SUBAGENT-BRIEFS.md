# Subagent Brief Templates

Every subagent starts with zero prior context. Copy and fill in the matching brief before dispatching.

---

## 0. Researcher Brief (`kit-researcher`)

Use for single-topic primary-source investigation OR fan out 2–4 parallel briefs (one question/lens per subagent) during discovery:

```text
Role: kit-researcher (BACKGROUND / FRESH CONTEXT — DO NOT EDIT PRODUCTION CODE)
Lens: <Technical & API | Product & Competitors | UX & Platform>
Question: <one sharp research question>

Read first:
- .shipkit/state.json (if present)
- docs/DECISIONS.md (if present)
- <relevant repo files so you don't re-research known facts>

Load these skills if installed:
- research

Rules:
- Primary sources first (official docs, source code, specs, first-party APIs/product pages).
- Cite every claim with URL + date checked + confidence (high/medium/low).
- Move anything unverified to an explicit Unknowns table.

Write:
- <docs/01-spec/research/<slug>.md OR docs/01-spec/research-brief.md (+ competitors.md)>

Report back:
- Top findings with sources, unknowns, and exact file path(s) written.
```

---

## 1. Builder Brief (`kit-sprint-builder`)

```text
Role: kit-sprint-builder
Task: Implement ticket <T-NN> (<ticket title>)

Read first:
- .shipkit/state.json
- docs/DECISIONS.md
- docs/01-spec/spec.md
- docs/01-spec/architecture.md (if present)
- docs/01-spec/tickets.md (focus on <T-NN>)
- docs/02-design/design-system.md and docs/02-design/ux-spec.md (if UI)

Load these skills if installed:
- implement-spec, tdd, karpathy-guidelines, ponytail, antislop-code
- <track skills: e.g. mobile-native, supabase-postgres-best-practices, figma-design-to-code>

Scope:
- Touch only files required for <T-NN>. No unrelated refactors.

Acceptance checks:
- <paste exact acceptance checks from ticket>

Before reporting back:
- Run: <typecheck command>, <lint command>, <test command>, <build command>
- Update progress.md
- Report files changed, exact command results, and anything left out of scope.
```

---

## 2. Independent Verifier Brief (`kit-independent-verifier`)

```text
Role: kit-independent-verifier (REPORT ONLY — DO NOT EDIT PRODUCTION CODE)
Scope: Verify <sprint / PR / commit range> against spec and acceptance checks.

Read ONLY:
- .shipkit/state.json
- docs/DECISIONS.md
- docs/01-spec/spec.md
- docs/01-spec/architecture.md (if present)
- docs/01-spec/tickets.md
- git diff <base>..HEAD

Load these skills if installed:
- code-review, ponytail-review, ponytail-debt, owasp-security, security-best-practices

Write:
- docs/04-verify/qa-report.md (PASS/FAIL verdict, blocker count, evidence for every check)

Report back:
- Verdict, blocker count, non-blocking count, and report path.
```

---

## 3. Design Verifier Brief (`kit-design-verifier`)

```text
Role: kit-design-verifier (REPORT ONLY — DO NOT EDIT CODE)
Scope: Audit built UI for <screens / routes> at 360px, 768px, and 1280px.

Read ONLY:
- .shipkit/state.json
- docs/02-design/design-system.md
- docs/02-design/ux-spec.md
- git diff <base>..HEAD

Load these skills if installed:
- webapp-testing, break-ui (report-only), core-web-vitals, performance, antislop-human, seo-aeo-best-practices

Run against:
- Local URL / Simulator: <http://localhost:PORT or simulator target>

Write:
- docs/04-verify/design-qa.md (PASS/FAIL verdict, blockers, screenshots in docs/04-verify/screenshots/)

Report back:
- Verdict, blocker count, screenshot paths, and report path.
```
