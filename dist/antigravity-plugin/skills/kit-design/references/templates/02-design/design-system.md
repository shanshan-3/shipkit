# Design System

- **Project:** `<project-name>`
- **Date:** `YYYY-MM-DD`
- **Source of Truth:** Local Tokens | Figma (`<URL>`)
- **Theme Support:** Light | Dark | Light + Dark

## 1. Visual Direction & Principles

- **Tone:** `<e.g., calm, crisp, high-craft editorial / utilitarian>`
- **Guardrails:** High visual hierarchy, generous whitespace, zero generic AI slop, WCAG 2.2 AA contrast.

## 2. Color Tokens

| Token | Light | Dark | Role | Contrast Pair & Ratio |
|---|---|---|---|---|
| `--bg` | `#ffffff` | `#0c0c0f` | Page background | — |
| `--panel` | `#f7f7f8` | `#16161b` | Surface / card | — |
| `--ink` | `#111114` | `#f4f4f6` | Primary text | vs `--bg`: `>= 15:1` (AAA) |
| `--muted` | `#52525b` | `#a1a1aa` | Secondary text | vs `--bg`: `>= 4.5:1` (AA) |
| `--accent` | `#2563eb` | `#60a5fa` | Primary interactive | Verify `>= 4.5:1` for text / `>= 3:1` for UI |
| `--danger` | `#dc2626` | `#f87171` | Destructive / error | Verify `>= 4.5:1` |
| `--line` | `#e4e4e7` | `#27272a` | Subtle border | — |

## 3. Typography

| Role | Font Family | Size (Mobile → Desktop) | Weight | Line Height | Tracking |
|---|---|---|---|---|---|
| Display / H1 | `<font>` | `28px → 40px` | `600` | `1.15` | `-0.02em` |
| Section / H2 | `<font>` | `20px → 24px` | `600` | `1.25` | `-0.01em` |
| Body | `<font>` | `15px–16px` | `400` | `1.6` | `0` |
| Mono / Label | `<mono>` | `12px–13px` | `500` | `1.4` | `0.01em` |

## 4. Spacing, Radius & Elevation

- **Spacing scale:** `4, 8, 12, 16, 24, 32, 48, 64px`
- **Container max width:** `<e.g., 1120px>` with `<16px mobile / 24px desktop>` horizontal gutter
- **Radii:** `sm: 6px`, `md: 10px`, `lg: 14px`, `full: 9999px`
- **Elevation:** Subtle borders first; shadows reserved for floating surfaces (menus, modals, active focus)

## 5. Core Components & Motion

- **Interactive primitives:** Buttons (`min-height: 44px` on touch), Inputs (`font-size >= 16px` on mobile), Cards, Dialogs/Sheets, Toasts.
- **Motion:** Fast, purposeful easing (`150–250ms` micro-interactions, GPU-composited `transform`/`opacity` only); honor `prefers-reduced-motion: reduce`.
