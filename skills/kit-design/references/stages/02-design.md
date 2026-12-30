# Stage 02: Design

**Shape the layout.** Define visual hierarchy, spacing, typography, color tokens, responsive behavior on phones and computers, and explicit loading, empty, and error states before writing feature UI code.

> Also serves as the target of the **`polish UI`** feedback loop (`/kit:polish`) from Stage 03.

## Inputs

- `.shipkit/state.json`
- `docs/DECISIONS.md`
- `docs/01-spec/spec.md`
- Existing brand assets, design tokens, or Figma URLs (if any)

## Recommended skills (load if installed)

Candidates, not a checklist: load at most 3 in total, counting stage and track skills together.

| Purpose | Skills |
|---|---|
| Core design systems & anti-slop discipline | `design-system`, `ui-ux-principles-and-standards`, `antislop`, `antislop-ui`, `antislop-layoutmobile`, `antislop-human`, `antislop-copywriting` |
| Web UI, craft & motion | `frontend-design`, `design-taste-frontend`, `ui-ux-pro-max`, `ui-styling`, `pick-ui-library`, `apple-design`, `emil-design-eng`, `impeccable`, `motion-design`, `html-prototype` |
| Mobile UI (Expo / React Native) | `appllama-app-design-skill`, `mobile-native`, `animate-expo`, `react-navigation` |
| Figma workflows | `figma-design-to-code`, `figma-generate-design`, `figma-generate-library`, `figma-implement-motion`, `figma-spec` |
| Branding / identity assets | `design`, `ip-as-logo` |

## Procedure

### 1. Check whether Stage 02 applies

If Gate 04 is `passed`, that cycle has shipped: start a new one with `/kit:spec`. If Gate 02 is already `passed` or `waived`, use `/kit:amend` for the change instead, because it also updates the tickets and reopens the later gates.

If the project has no user interface (e.g., pure backend API or CLI library), ask the user whether to waive Gate 02 or use it briefly to specify CLI/API ergonomics.

### 2. Run the live design interview

Ask one decision per question with a recommended option:

1. **Aesthetic & tone:** Visual direction, light/dark mode support, reference sites or apps.
2. **Existing design source:** Figma link, existing component library (e.g., shadcn/ui, native Expo controls), or greenfield tokens.
3. **Key screens & layout structure:** Primary navigation model and information hierarchy on desktop vs mobile.
4. **Motion & feel:** Subtle functional transitions vs expressive motion, and reduced-motion behavior.
5. **Copy voice:** Tone for headings, empty states, CTAs, and error messages.

Confirm the summary before writing documents. Log decisions in `docs/DECISIONS.md`.

### 3. Write the Stage 02 documents

Create `docs/02-design/` from `templates/02-design/`:

- **`docs/02-design/design-system.md`** — Color palette (light/dark if supported) with WCAG 2.2 AA contrast verification (4.5:1 normal text, 3:1 large text & UI controls), typography scale, spacing rhythm, border/radius/shadow tokens, and component primitives.
- **`docs/02-design/ux-spec.md`** — Screen-by-screen breakdown covering:
  - Layout at each **target size**, recorded in the document: **360px** (mobile), **768px** (tablet), and **1280px** (desktop) on the web, or the device sizes in `tracks/mobile-expo.md` for a native app. Later stages test exactly these sizes.
  - Tap targets (`>= 44x44px` on touch devices) and keyboard focus order.
  - Explicit **default, loading, empty, error, hover, active, focus-visible, and disabled** states for every interactive view.
  - Motion timing/easing rules and `prefers-reduced-motion` fallback.

### 4. Optional prototype or Figma sync

- If layout or interaction feel is uncertain, build a single-file throwaway `html-prototype` for fast visual review.
- If the `figma` track is active, follow `tracks/figma.md` to pull design context or push the design system/screens to Figma.

## The `polish UI` feedback loop (`/kit:polish`)

When invoked during Stage 03 (`Build & Iterate`), do NOT rewrite the spec or add features. Instead:

1. Confirm Gates 01 and 02 are `passed` or `waived`; if not, stop and name the missing gate. Then inspect the built screens against `design-system.md` and `ux-spec.md`.
2. Load `impeccable` if installed, for small refinements only: use `docs/02-design/` instead of its `PRODUCT.md` and `DESIGN.md`, skip its `init`, and ask the user before running its launcher, which downloads a program on first use. Add at most 2 that match the problem: `break-ui` (extreme data; remove its demo-data toggle before committing), `emil-design-eng` (interaction feel), `improve-animations` or `find-animation-opportunities` (motion), `antislop-ui` (generic look), `humanizer` (copy).
3. Fix spacing inconsistencies, weak visual hierarchy, generic AI copy, missing loading/empty/error states, mobile overflow, sticky hover bugs, and awkward transitions.
4. Update `design-system.md` / `ux-spec.md` only if an intentional design decision changed (and log it in `docs/DECISIONS.md`).

## Outputs

- `docs/02-design/design-system.md`
- `docs/02-design/ux-spec.md`
- Updated `docs/DECISIONS.md`

## Lite mode differences

- Combines tokens and key screen states into a concise `docs/02-design/design-system.md`.
- Skips separate `ux-spec.md` if the app has 3 or fewer screens (still documents loading/empty/error states).

## Gate 02

Stage 02 passes only when ALL of the following are true:

- [ ] Color, typography, and spacing tokens are defined and pass WCAG 2.2 AA contrast.
- [ ] Layouts are explicitly specified for every target size with no horizontal overflow (web: 360px, 768px, and 1280px; native app: the phone sizes, and tablet if supported, recorded in the design docs).
- [ ] Loading, empty, and error states are defined for every key view.
- [ ] The user explicitly approves the design (or waives Gate 02).

Record `"2": "passed"` (or `"waived"`) and advance `"currentStage": 3` in `.shipkit/state.json`.
