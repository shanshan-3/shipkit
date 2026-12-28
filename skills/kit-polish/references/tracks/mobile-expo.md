# Track: Mobile (Expo / React Native)

Active when `tracks.mobile` is `true` in `.shipkit/state.json`. Covers iOS and Android apps built with Expo and React Native.

## Recommended skills (load if installed)

Candidates, not a checklist: load at most 3 in total, counting stage and track skills together.

- **Stage 01 (Spec):** `research`, `domain-modeling`
- **Stage 02 (Design):** `appllama-app-design-skill`, `apple-design`, `design-system`, `animate-expo`, `react-navigation`, `antislop-ui`, `antislop-human`
- **Stage 03 (Build & Polish):** `react-native-best-practices`, `animate-expo`, `react-navigation`, `tdd`, `karpathy-guidelines`
- **Stage 04 (Verify & Ship):** `ponytail-review`, `diagnosing-bugs`, `owasp-security`

## Stage additions

### Stage 01 — Spec Planning
- Confirm target platforms (iOS, Android, Web), Expo managed vs bare/dev-client workflow, offline behavior, and native permissions (camera, notifications, location).
- Define navigation semantics upfront: tabs, stacks, modals, sheets, and one-way doors (e.g., post-onboarding replace where back must not exist).

### Stage 02 — Design
- Follow native HIG / Material conventions: safe-area insets, dynamic type scaling, native sheets/headers, thumb-zone ergonomics, and dark mode semantic tokens.
- Specify Reanimated / Gesture Handler motion (UI-thread properties only, interruptible springs, haptics via `expo-haptics`, and reduced-motion fallback).
- Define loading skeletons, empty states, offline banners, and retryable error states for every screen.

### Stage 03 — Build & Iterate
- Keep JS thread unblocked: use `FlashList` for long lists, avoid heavy render-path allocations, run animations on the UI thread with Reanimated worklets (`react-native-best-practices`).
- Verify safe areas on notched devices and keyboard avoidance on every form screen.

### Stage 04 — Verify & Ship
- Verify on iOS Simulator / Android Emulator (and real hardware when possible) for smooth 60/120fps motion, gesture feel, cold start, and memory stability.
- Check app icons, splash screen, permissions copy, bundle IDs, signing, and EAS / store submission checklist before shipping.
