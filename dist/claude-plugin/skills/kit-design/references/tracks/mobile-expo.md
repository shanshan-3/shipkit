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

**Build policy: one development build, then one full build.** This replaces the generic "build check" for mobile apps.

1. **Design approved (Gate 02), `/kit:build` starts:** build the dev app once (on Android, the dev APK) and install it.
2. **During all development:** use that same dev app to test every ticket.
3. **Everything done and passing:** build the full app once (on Android, the full release APK) and test the whole app in it.

| When | What to do |
|---|---|
| First ticket, with no usable development build installed | Make **one** development build (for example `npx expo run:android` or `npx expo run:ios`) and install it. Record its platform, date, and commit in `progress.md`. |
| Every ticket after that | Reuse that build: start the dev server (`npx expo start --dev-client` if `expo-dev-client` is installed, otherwise `npx expo start`), reload, and test the change in the app. **Do not build another APK, AAB, or IPA.** |
| Native code or config changed (native package, permissions, config plugin, icon or splash, Expo SDK) | Remake the development build once, then keep reusing it. |
| All sprint tickets are done, every check passes, and all code is committed | Make **one** full build per target platform: a standalone release-mode app (for example `npx expo run:android --variant release` or `npx expo run:ios --configuration Release`). Install it and test every core flow with the dev server stopped. Record its file path, commit, and result in `progress.md`. |

- If a check fails, fix it in the development build first. Never use a full build to look for bugs.
- If the full build fails or shows a bug, fix and retest in the development build, then make the full build again. The same applies after `fix & refine`: one new full build once all blockers are fixed.
- Build locally by default. Ask before using EAS cloud builds, because they upload the project and use build quota.
- If GitHub Actions or another cloud service makes the builds, never start one on an ordinary push. Start it only by hand or with a tag.
- If a platform cannot be built on this machine (for example iOS on Windows), say so and ask the user how to proceed. Never report it as tested.

### Stage 04 — Verify & Ship
- Test the full build from Stage 03; do not build again while no code has changed since its recorded commit. If it is missing or older than the code, return to `/kit:build`.
- Verify on iOS Simulator / Android Emulator (and real hardware when possible) for smooth 60/120fps motion, gesture feel, cold start, and memory stability.
- Check app icons, splash screen, permissions copy, bundle IDs, signing, and EAS / store submission checklist before shipping.
