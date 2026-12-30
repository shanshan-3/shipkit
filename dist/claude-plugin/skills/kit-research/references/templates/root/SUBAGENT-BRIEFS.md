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
- research (do the work yourself; do not start another agent)

This brief wins over any skill: skip a skill's own setup, questions, and verdicts, and never let a skill download or install its own tools.

Rules:
- Primary sources first (official docs, source code, specs, first-party APIs/product pages).
- Cite every claim with URL + date checked + confidence (high/medium/low).
- Move anything unverified to an explicit Unknowns table.

Write:
- docs/01-spec/research/<slug>.md (a different file for each researcher; the main session combines them into research-brief.md and competitors.md)

Report back:
- Top findings with sources, unknowns, and exact file path(s) written.
```

---

## 1. Builder Brief (`kit-sprint-builder`)

Use for a ticket or a QA fix. Keep the lines that fit and delete the others.

```text
Role: kit-sprint-builder
Task: <Implement ticket T-NN (title) | Fix QA blocker (finding title)>
Sprint: <currentSprint>

Read first:
- .shipkit/state.json
- docs/DECISIONS.md
- Ticket: docs/01-spec/tickets.md, or the Tickets table in spec.md (only <T-NN>)
- QA fix: <docs/04-verify/qa-report.md or design-qa.md> (only <finding title>)
- docs/01-spec/spec.md (only <AC-NN, ...>; the full spec if the ticket is unclear)
- docs/01-spec/architecture.md (only <sections>, if present)
- docs/02-design/design-system.md and docs/02-design/ux-spec.md (only <screens / components>, if UI)

Track rules: <Stage 03 rules copied from each active track file; for mobile include the build policy>

Load these skills if installed:
- ponytail, tdd (take test boundaries from the acceptance checks below; if unclear, stop and report the question)
- <at most one that matches this ticket: e.g. supabase-postgres-best-practices, mobile-native, figma-design-to-code, or diagnosing-bugs for a QA fix>

This brief wins over any skill: skip a skill's own setup, questions, and verdicts, and never let a skill download or install its own tools.

Scope:
- Touch only files required for <T-NN or the blocker>. No unrelated refactors.
- QA fix: reproduce it and fix the root cause. Do not edit the QA reports.

Acceptance checks:
- <paste exact acceptance checks from the ticket, or the failed check that must now pass>

Before reporting back:
- Run: <typecheck command>, <lint command>, <test command>, <build command; mobile app: "test in the existing development build, no new APK; if the app is missing, reinstall builds/dev.apk">
- Update progress.md and docs/03-build/sprint-logs/sprint-<currentSprint>.md (full mode)
- QA fix: add the blocker title under "## Fixed Blockers" in progress.md
- Ticket: mark <T-NN> `done` where it is listed if its acceptance checks pass (GitHub Issues: progress.md only)
- Commit the slice locally as one small commit; stage files by name, never `git add -A`, and never commit .env files or keys (never push)
- Report files changed, commit SHA, exact command results, and anything left out of scope.
```

---

## 2. Independent Verifier Brief (`kit-independent-verifier`)

```text
Role: kit-independent-verifier (REPORT ONLY — DO NOT EDIT PRODUCTION CODE)
Commit range: <baseCommit SHA> to <HEAD SHA>
Mode: <full | lite>   UI: <yes | no>
Local URL (lite mode with UI): <http://localhost:PORT>
Target sizes (lite mode with UI): <from docs/02-design/>
Track checks (required): <Stage 04 checks copied from each active track file, without the Release items>
Ticket checks (GitHub Issues only): <issue number + acceptance checks>
Full build (mobile app): <file path + commit from App Builds in progress.md; reuse it, do not rebuild>
Scope: Verify that commit range against spec and acceptance checks.

Read ONLY:
- .shipkit/state.json
- docs/DECISIONS.md
- docs/01-spec/spec.md
- docs/01-spec/architecture.md (if present)
- docs/01-spec/tickets.md (if present; lite mode may keep tickets in spec.md)
- README.md and the code under review
- git diff <baseCommit SHA> <HEAD SHA>
- docs/02-design/design-system.md and ux-spec.md (lite mode with UI only, if present)

Load these skills if installed:
- ponytail-review (on the commit range above), owasp-security
- <at most one more that fits: e.g. webapp-testing for lite mode with UI, ponytail-debt for many shortcut comments>

This brief wins over any skill: skip a skill's own setup, questions, and verdicts, and never let a skill download or install its own tools.

Write:
- docs/04-verify/qa-report.md (PASS/FAIL/INCOMPLETE verdict, blocker count, evidence for every check; a required check that did not run means INCOMPLETE)

Report back:
- Verdict, blocker count, non-blocking count, and report path.
```

---

## 3. Design Verifier Brief (`kit-design-verifier`)

```text
Role: kit-design-verifier (REPORT ONLY — DO NOT EDIT CODE)
Scope: Audit built UI for <screens / routes>.
Target sizes: <from docs/02-design/; web default 360px, 768px, 1280px; native app: the device sizes in the mobile track>
Track checks (required): <screen-related Stage 04 checks copied from each active track file>

Read ONLY:
- .shipkit/state.json
- docs/02-design/design-system.md
- docs/02-design/ux-spec.md
- git diff <baseCommit SHA> <HEAD SHA>

Load these skills if installed:
- webapp-testing, break-ui (report-only: enter its worst-case data through the running app; never add fixtures or a toggle to the code)
- <at most one more that fits: e.g. core-web-vitals, seo-aeo-best-practices>

This brief wins over any skill: skip a skill's own setup, questions, and verdicts, and never let a skill download or install its own tools.

Run against:
- Local URL / Simulator: <http://localhost:PORT, or simulator target + full build path (mobile app; do not rebuild)>

Write:
- docs/04-verify/design-qa.md (PASS/FAIL/INCOMPLETE verdict, blockers, screenshots in docs/04-verify/screenshots/; a required check that did not run means INCOMPLETE)

Report back:
- Verdict, blocker count, screenshot paths, and report path.
```
