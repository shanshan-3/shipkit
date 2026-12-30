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
- List every native package and permission the app needs in `architecture.md` (`spec.md` in lite mode), because they all go into the one development build.
- Define navigation semantics upfront: tabs, stacks, modals, sheets, and one-way doors (e.g., post-onboarding replace where back must not exist).

### Stage 02 — Design
- **Target sizes for a native app** (these replace 360px / 768px / 1280px): a small phone (about `360x640dp`) and a large phone (about `412x915dp`), plus a tablet (about `800x1280dp`) only if the spec supports tablets. Record them in the design docs. If the app also ships on the web, add the web sizes for that version.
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
| First ticket, and no usable development build exists (installed, saved, or recorded) | Read all tickets, then install and configure **every** native package and permission they need, plus `expo-dev-client`, so later tickets do not force another build. Then make **one** development build (for example `npx expo run:android --all-arch`, so one APK works on emulators and phones, or `npx expo run:ios`). |
| Every ticket after that | Reuse that build: start the dev server (`npx expo start --dev-client`; without the flag it may open Expo Go), reload, and test the change in the app. **Do not build another APK, AAB, or IPA.** |
| The dev app is missing from the device (a new device, or the full app replaced it, because both use the same app ID) | Reinstall the saved file. **Do not rebuild.** On Android: `adb install -r builds/dev.apk`. If Android refuses because the installed app is newer or signed differently, uninstall that app first. On the user's own phone, ask before uninstalling, because it deletes the app's data. |
| Native code or config changed (native package, permissions, config plugin, icon or splash, Expo SDK; a version number alone does not count) | Add whatever the remaining tickets need too, refresh the native folders (below), and remake the development build once. Then keep reusing it. |
| All sprint tickets are done, no blocker is open, every check passes, and all code is committed | Refresh the native folders (below), then make **one** full build per target platform: a standalone release-mode app (for example `npx expo run:android --variant release` or `npx expo run:ios --configuration Release`). Install it and test every core flow with the dev server stopped. |

- **Save and record every build.** Copy it out of `android/` or `ios/` into `builds/` (on Android, `builds/dev.apk` and `builds/full.apk`), and add that folder to `.gitignore`. Record its platform, file, commit, date, and result under `## App Builds` in `progress.md`. Check that list before building anything, and save and list an existing build that is missing from it.
- **Refresh the native folders.** `npx expo run` reuses existing `android/` and `ios/` folders, so changes in `app.json` (version, icon, permissions) would be left out. If Git ignores these folders (the Expo default), run `npx expo prebuild --clean`, which deletes and remakes them. If they are committed, never run prebuild, because it would wipe changes made by hand: edit the native files instead.
- If a check fails, fix it in the development build first. Never use a full build to look for bugs.
- If the full build fails or shows a bug, fix and retest in the development build, then make the full build again. The same applies after `fix & refine`: one new full build once all blockers are fixed. `/kit:polish` never makes a build: if it changes code after the full build, `/kit:build` makes one new full build when polishing is finished.
- Build locally by default. Ask before using EAS cloud builds, because they upload the project and use build quota.
- If GitHub Actions or another cloud service makes the builds, never start one on an ordinary push. Start it only by hand or with a tag.
- If a platform cannot be built on this machine (for example iOS on Windows), say so and ask the user how to proceed. Never report it as tested.

### Stage 04 — Verify & Ship
- Test the full build from Stage 03; do not build again while no code has changed since its recorded commit. If it is missing or older than the code, return to `/kit:build`.
- Test at the target sizes from Stage 02, on each platform in the spec. Desktop width, Core Web Vitals, and SEO/AEO are `N/A` for a native app. Also check safe areas, large system text, screen reader labels (TalkBack / VoiceOver), Android back button behavior, and offline behavior.
- Drive Android with `adb`: `adb install <apk>`, `adb shell input tap <x> <y>`, and `adb shell screencap -p /sdcard/s.png` followed by `adb pull /sdcard/s.png`. In Git Bash on Windows, put `MSYS_NO_PATHCONV=1` before commands that use `/sdcard/`, or Git Bash changes the path. If no emulator, simulator, or device is available, mark the screen checks `NOT CHECKED`.
- Verify on iOS Simulator / Android Emulator (and real hardware when possible) for smooth 60/120fps motion, gesture feel, cold start, and memory stability.
- Check app icons, splash screen, permissions copy, and bundle IDs in the full build.
- **Release:** complete the signing and store submission checklist (store listing, privacy details, EAS setup if used).
- **Release, store build:** the Stage 03 full build is for testing and is not signed for store submission by default. After the user approves publishing, make one store-signed build (Android AAB, iOS IPA) from the verified code, without changing any code. Ask before using EAS. Keep keystores and signing passwords out of Git.
