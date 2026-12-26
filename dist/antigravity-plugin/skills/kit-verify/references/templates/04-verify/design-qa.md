# Independent Design & UX QA Report

- **Date:** `YYYY-MM-DD`
- **Verifier:** `kit-design-verifier` (fresh context)
- **Target Tested:** `<local URL / simulator>`
- **Verdict:** `PASS` | `FAIL`
- **Open Blockers:** `0`

## 1. Viewport & Responsive Checks

| Viewport | Status | Horizontal Overflow? | Screenshot | Notes |
|---|---|---|---|---|
| Mobile (`360px`) | PASS / FAIL | No / Yes | `screenshots/mobile-360.png` | — |
| Tablet (`768px`) | PASS / FAIL | No / Yes | `screenshots/tablet-768.png` | — |
| Desktop (`1280px`) | PASS / FAIL | No / Yes | `screenshots/desktop-1280.png` | — |

## 2. UI State Coverage

| Screen | Default | Loading | Empty | Error | Focus / Disabled |
|---|---|---|---|---|---|
| `<Screen 1>` | PASS / FAIL | PASS / FAIL | PASS / FAIL | PASS / FAIL | PASS / FAIL |

## 3. Accessibility, Speed, Stress & SEO/AEO

- **WCAG 2.2 AA (contrast, focus, keyboard, labels, reduced motion):** PASS / FAIL
- **Worst-Case Data (`break-ui`, report-only):** PASS / FAIL — `<long text, 0 items, huge counts, emoji>`
- **Core Web Vitals / Console Errors:** PASS / FAIL — `<LCP/CLS/INP notes, 0 console errors>`
- **SEO / AEO Metadata (if public web):** PASS / FAIL / N/A

## 4. Findings

### Blockers (must fix before shipping)
- None.

### Major / Polish Suggestions
- None.
