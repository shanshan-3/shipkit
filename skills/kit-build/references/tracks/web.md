# Track: Web

Active when `tracks.web` is `true` in `.shipkit/state.json`. Covers websites, landing pages, portfolios, and full web applications.

## Recommended skills (load if installed)

Candidates, not a checklist: load at most 3 in total, counting stage and track skills together.

- **Stage 01 (Spec):** `research`, `html-wireframe`
- **Stage 02 (Design):** `frontend-design`, `design-taste-frontend`, `ui-ux-pro-max`, `design-system`, `ui-styling`, `pick-ui-library`, `apple-design`, `emil-design-eng`, `impeccable`, `motion-design`, `antislop`, `antislop-ui`, `antislop-layoutmobile`, `antislop-human`, `antislop-copywriting`, `html-prototype`
- **Stage 03 (Build & Polish):** `mobile-native`, `impeccable`, `emil-design-eng`, `find-animation-opportunities`, `improve-animations`, `frontend-optimization`
- **Stage 04 (Verify & Ship):** `webapp-testing`, `break-ui`, `core-web-vitals`, `performance`, `frontend-optimization`, `seo-aeo-best-practices`, `owasp-security`

## Stage additions

### Stage 01 — Spec Planning
- Clarify whether the site is public (SEO/AEO matters) or authenticated app.
- Record target browsers and minimum mobile viewport (`360px`).

### Stage 02 — Design
- Specify responsive layout behavior at `360px`, `768px`, and `1280px`.
- Guard against mobile web pitfalls (`mobile-native`): `100dvh` instead of `100vh`, sticky hover guards (`@media (hover: hover)`), `>= 16px` inputs to avoid iOS auto-zoom, safe-area insets, and `44x44px` tap targets.
- Verify WCAG 2.2 AA contrast and visible keyboard focus states.

### Stage 03 — Build & Iterate
- Keep images optimized (modern formats, explicit dimensions to prevent CLS, lazy-load below the fold) and fonts preloaded cleanly.
- Implement semantic HTML landmarks (`header`, `main`, `nav`, `footer`) and proper heading hierarchy.

### Stage 04 — Verify & Ship
- Test in a real browser (`webapp-testing`) at desktop (`1280x800`) and mobile (`390x844` / `360x800`).
- Audit Core Web Vitals (`LCP`, `CLS`, `INP`) and check console/network tabs for errors.
- For public pages, verify meta title/description, canonical URL, Open Graph tags, JSON-LD, `robots.txt`, and `sitemap.xml` (`seo-aeo-best-practices`).
