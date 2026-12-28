# Models and Effort Guide

Match model strength and reasoning effort to the cognitive demand of each ShipKit stage.

| Stage / Subagent | Recommended Tier | Reasoning Effort | Why |
|---|---|---|---|
| **01 Spec Planning** (`kit-spec`) | Strongest reasoning model | High | Catches scope ambiguity, edge cases, and architecture mistakes before code exists |
| **02 Design** (`kit-design`) | Strong reasoning + visual/UI model | Medium–High | Produces cohesive tokens, responsive layouts, and complete UI states |
| **03 Build & Iterate** (`kit-build`) | Fast, strong coding model | Medium | Tight edit-test loops and clean vertical slices |
| **Loop: `polish UI`** (`kit-polish`) | Strong UI/design model | Medium–High | High visual taste and micro-interaction judgment |
| **04a Verify** (`kit-verify`) | Strong reasoning model — **different model family** when possible | High | Breaks confirmation bias and catches subtle logic, security, or layout defects |
| **04b Ship & Sync** (`kit-ship`, `kit-sync`, `kit-status`) | Fast/balanced model | Low–Medium | Mechanical doc sync, changelogs, and checklists |

## Cross-family verification tip

If you built Stage 03 with Model Family A (for example, Gemini or Claude), running `kit-verify` in a fresh session with Model Family B catches blind spots the builder model shares with itself.
