# Stage 03: Build & Iterate

**Build & refine.** Use AI to move fast through setup and repetitive code while reviewing and adjusting every change by hand so the codebase stays clean, tested, and reliable.

## Inputs

- `.shipkit/state.json`
- `docs/DECISIONS.md`
- `docs/01-spec/spec.md`, `architecture.md`, `tickets.md` (or GitHub Issues)
- `docs/02-design/design-system.md`, `ux-spec.md`
- `docs/04-verify/qa-report.md` and `design-qa.md` (when returning via the `fix & refine` loop)

## Recommended skills (load if installed)

Candidates, not a checklist: load at most 3 in total, counting stage and track skills together.

| Purpose | Skills |
|---|---|
| Core implementation & lean code | `tdd`, `karpathy-guidelines`, `ponytail`, `antislop-code`, `setup-pre-commit` |
| TypeScript testing | `migrate-to-shoehorn` |
| Stack-specific build quality | `react-native-best-practices`, `mobile-native`, `supabase-postgres-best-practices` |
| Bug diagnosis (`fix & refine` loop) | `diagnosing-bugs` |
| UI refinement (`polish UI` loop) | `impeccable`, `emil-design-eng`, `break-ui`, `find-animation-opportunities`, `improve-animations`, `antislop-ui`, `humanizer` |
| **Manual-only:** suggest to the user, never load | `triage` (sorting GitHub Issues), `setup-ts-deep-modules`, `improve-codebase-architecture` |

## Procedure

### 1. Select the next slice

1. Read `.shipkit/state.json`, `progress.md`, and `docs/01-spec/tickets.md` (or open GitHub Issues). Gates 01 and 02 must be `passed` or `waived`; if not, stop and name the missing gate. If Gate 04 is already `passed`, that cycle has shipped: start a new one with `/kit:spec`.
2. If `currentSprint` in `.shipkit/state.json` is blank, set it before the first ticket: `01`, or one higher than the last sprint in `progress.md` or `docs/03-build/sprint-logs/`. Put the same number in `progress.md`. One sprint covers every ticket in the current cycle, including blocker fixes and amended tickets.
3. **A ticket the user names goes first.** If blockers are open, say so; if it depends on an unfinished ticket, ask before building it. Otherwise, if returning from Stage 04 via **`fix & refine`**, prioritize open blockers from `docs/04-verify/qa-report.md` and `design-qa.md` first. A blocker is open unless it is listed under `## Fixed Blockers` in `progress.md`, or waived in `docs/DECISIONS.md` for the commit that report reviewed. If the same blocker survives 3 fixes logged in `progress.md`, stop and ask the user whether to try another way, amend, or waive it.
4. With no ticket named and no open blockers, take the next ticket that is not `done` and whose dependencies are `done`. If every ticket is `done` and no blocker is open (for example after `/kit:polish`), run the checks in part 3 and go to part 5. Build **one ticket or coherent vertical slice** at a time. Never try to build an entire app in one giant unreviewable pass.

### 2. Implement cleanly (small diffs, lean code, real states)

1. Follow `karpathy-guidelines` and `ponytail` (built-in fallback if not installed):
   - **YAGNI first:** skip unrequested options, config, or abstractions.
   - **Reuse before writing:** use existing repo helpers, then standard library/platform features, before adding a dependency.
   - **Smallest complete diff:** touch only files required by the current ticket; no unrelated refactors.
   - **Mark deferrals explicitly:** if taking a deliberate shortcut, leave a `shortcut:` comment naming its ceiling and upgrade trigger so Stage 04 (`ponytail-debt`) surfaces it.
2. Write unit/integration tests alongside the implementation (`tdd` for business logic, state machines, APIs, and bug fixes). Take test boundaries from the ticket's acceptance checks. If the ticket leaves them unclear, ask the user; a subagent reports the question back instead of waiting.
3. For interface work:
   - Use tokens from `docs/02-design/design-system.md` (no scattered magic values).
   - Implement **loading, empty, error, focus, and disabled** states from `ux-spec.md` on the first pass.
   - Check layout at the smallest and largest target sizes from the design docs as you build.
4. Keep comments clean (`antislop-code`): explain *why*, never narrate obvious syntax.

### 3. Self-check before pausing for review

Run the project's actual verification commands:
- Typecheck (e.g., `tsc --noEmit`)
- Lint / format check
- Unit / integration tests (from long output, keep the command, exit code, summary, and failures)
- Local dev server or build check to confirm the app boots cleanly. **Mobile track:** test in the existing development build and do not build an APK per ticket; follow the build policy in `tracks/mobile-expo.md`

Do NOT mark the sprint or feature as verified — Stage 04's independent verifier owns that verdict.

### 4. Log progress, commit, and trigger loops when needed

1. Update `progress.md` with what was completed, commands run, and next ticket. Mark the ticket `done` where it is listed (`docs/01-spec/tickets.md`, or `spec.md` in lite mode) only when its acceptance checks pass. With GitHub Issues, record it as done in `progress.md` and ask before closing the issue. For a blocker, add its title under `## Fixed Blockers` in `progress.md` and leave the QA reports as written; `/kit:verify` clears that list when it writes new reports.
2. Write or append to `docs/03-build/sprint-logs/sprint-NN.md`, where `NN` is `currentSprint`.
3. **Commit the slice locally** as one small commit, including its doc updates. Stage files by name, never with `git add -A` or `git add .`, and check `git diff --cached --name-only` for `.env` files, keys, or build output before committing. If `.env` is not ignored, fix `.gitignore` first. Never push without approval. If the user prefers to commit themselves, pause for them to do it.
4. **Need UI polish?** Run `/kit:polish` (`polish UI` loop → Stage 02).
5. **Scope changed mid-build?** Run `/kit:amend` before coding the change so docs never silently drift.
6. **Stop after one ticket** (or one round of blocker fixes) with a short summary: what changed, check results, commit, and next ticket. Continue only if the user asked you to keep going or this is `/kit:run`.
7. **Ready for QA?** Finish the sprint (part 5), then advance to Stage 04 (`/kit:verify`).

### 5. Finish the sprint

When every ticket is `done` and no blocker is open:

1. Set the release version if the project publishes one (a store app, a package, or tagged releases): use the last number logged in `docs/DECISIONS.md` for this cycle if it is not noted as published, otherwise ask the user and log it there. If the code has a different one, update it (`package.json`, or `app.json` with its Android `versionCode` and iOS `buildNumber`) and commit. Doing this later counts as a code change and forces another verification.
2. Run every check once more on the committed code.
3. **Mobile track:** make the one full build and test the whole app in it. Skip this if the full build listed under `## App Builds` in `progress.md` already matches the code.
4. Check Gate 03 below, update `.shipkit/state.json`, and commit the state and docs.

## Dispatching a builder subagent (optional)

For well-scoped tickets, dispatch `agents/sprint-builder.md` with a complete brief naming:
- Files to read (`spec.md`, `architecture.md`, `design-system.md`, `DECISIONS.md`)
- Exact ticket ID and acceptance checks, or the QA blocker, its report, and the check that must now pass
- The current sprint number
- The Stage 03 rules of each active track, including the mobile build policy
- Skills to load
- Test/lint commands that must pass before reporting back

## Outputs

- Working, tested code in small, reviewable local commits
- Updated `progress.md`
- `docs/03-build/sprint-logs/sprint-NN.md`

## Lite mode differences

- If there is no `tickets.md`, tickets are in the `## Tickets` table of `docs/01-spec/spec.md`. Read and update them there.
- Updates `progress.md` directly; skips separate `docs/03-build/sprint-logs/` files unless the project spans multiple sprints.

## Gate 03

Stage 03 passes only when ALL of the following are true:

- [ ] All planned tickets for the current sprint/release are implemented and marked `done`.
- [ ] No blocker from the last QA reports is open: each one is listed under `## Fixed Blockers` in `progress.md` or waived in `docs/DECISIONS.md`.
- [ ] Typecheck, lint, and automated tests pass with real command output.
- [ ] The app builds and runs locally without runtime errors (mobile track: one full build, made after all tickets pass, is installed and tested).
- [ ] Every UI screen implements its loading, empty, and error states.
- [ ] `progress.md` is updated.
- [ ] All code changes are committed (`git status` shows no uncommitted or untracked code).

Record `"3": "passed"` and advance `"currentStage": 4` in `.shipkit/state.json`.
