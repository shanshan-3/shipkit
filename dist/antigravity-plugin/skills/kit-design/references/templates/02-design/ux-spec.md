# UX & Responsive Specification

- **Project:** `<project-name>`
- **Date:** `YYYY-MM-DD`

## 1. Breakpoints & Navigation

| Viewport | Width | Navigation Pattern | Layout Grid |
|---|---|---|---|
| Mobile | `360px–767px` | `<bottom tabs / top bar + drawer>` | Single column, `16px` gutter |
| Tablet | `768px–1279px` | `<compact top nav / collapsible rail>` | 2-column where appropriate |
| Desktop | `1280px+` | `<top nav / persistent sidebar>` | Multi-column, max content width |

**Native app:** replace these rows with the device sizes from the mobile track (small phone, large phone, and tablet only if supported). Stage 04 tests exactly the sizes listed here.

## 2. Screen Inventory & State Matrix

Every screen MUST define all four core data states before Stage 03 build begins:

| Screen / Route | Default State | Loading State | Empty State | Error State |
|---|---|---|---|---|
| `<Screen 1>` | `<primary layout>` | `<skeleton matching layout>` | `<clear explanation + 1 CTA>` | `<plain message + retry action>` |
| `<Screen 2>` | `<primary layout>` | `<skeleton / spinner>` | `<empty guidance>` | `<inline alert + retry>` |

## 3. Interaction & Accessibility Checklist

- [ ] Every touch target is `>= 44x44px` with adequate spacing.
- [ ] Full keyboard navigation works (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`) with visible `:focus-visible` ring.
- [ ] Hover effects are guarded behind `@media (hover: hover)` so touch screens do not stick.
- [ ] All form inputs have explicit `<label>` elements and accessible error messages (`aria-describedby`).
- [ ] No information is conveyed by color alone.
- [ ] `prefers-reduced-motion` disables or minimizes non-essential animation.
