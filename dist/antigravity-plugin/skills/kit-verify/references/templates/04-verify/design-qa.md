# Independent Design & UX QA Report

- **Date:** `YYYY-MM-DD`
- **Verifier:** `kit-design-verifier` (fresh context)
- **Commit Range:** `<baseCommit>` to `<reviewed HEAD SHA>`
- **Target Tested:** `<local URL / simulator>`
- **Verdict:** `<PASS | FAIL | INCOMPLETE>`
- **Open Blockers:** `<count>`
- **Required Checks Not Run:** `<count>`

## 1. Target Size & Responsive Checks

For a native app, replace these rows with the target sizes from the brief.

| Viewport | Status | Horizontal Overflow? | Screenshot | Notes |
|---|---|---|---|---|
| Mobile (`360px`) | PASS / FAIL / NOT CHECKED | No / Yes | `screenshots/mobile-360.png` | — |
| Tablet (`768px`) | PASS / FAIL / NOT CHECKED | No / Yes | `screenshots/tablet-768.png` | — |
| Desktop (`1280px`) | PASS / FAIL / NOT CHECKED | No / Yes | `screenshots/desktop-1280.png` | — |

## 2. UI State Coverage

| Screen | Default | Loading | Empty | Error | Focus / Disabled |
|---|---|---|---|---|---|
| `<Screen 1>` | PASS / FAIL / NOT CHECKED | PASS / FAIL / NOT CHECKED | PASS / FAIL / NOT CHECKED | PASS / FAIL / NOT CHECKED | PASS / FAIL / NOT CHECKED |

## 3. Accessibility, Speed, Stress & SEO/AEO

- **WCAG 2.2 AA (contrast, focus, keyboard, labels, reduced motion):** PASS / FAIL / NOT CHECKED
- **Worst-Case Data (`break-ui`, report-only):** PASS / FAIL / NOT CHECKED — `<long text, 0 items, huge counts, emoji>`
- **Core Web Vitals (web):** PASS / FAIL / NOT CHECKED / N/A — `<LCP/CLS/INP notes>`
- **Cold Start, Scrolling & Animation (native app):** PASS / FAIL / NOT CHECKED / N/A — `<notes>`
- **Console / Runtime Errors:** PASS / FAIL / NOT CHECKED — `<0 errors>`
- **SEO / AEO Metadata (if public web):** PASS / FAIL / NOT CHECKED / N/A

## 4. Track Checks

One row for each track check in the brief. Write "None" if no track is active.

| Track | Check | Result | Evidence |
|---|---|---|---|
| `<track>` | `<check from the brief>` | PASS / FAIL / NOT CHECKED / N/A | `<evidence>` |

## 5. Findings

### Blockers (must fix before shipping)
- `<finding with evidence>` — or "None" after completing every check

### Not Checked (any required item here makes the verdict `INCOMPLETE`)
- `<check>` — `<why it could not run>` — or "None" after confirming every check ran

### Major / Polish Suggestions
- `<finding with evidence>` — or "None" after completing every check
