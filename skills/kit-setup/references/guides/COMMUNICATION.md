# Communication Styles

ShipKit separates **how the agent chats with you** from **how it writes project documents**.

- **Chat** follows `chatStyle` in `.shipkit/state.json`.
- **Documents** (`docs/**`) are **always complete, structured, and formal**, regardless of `chatStyle`.

## Styles

Pick **one** `chatStyle` per project in `.shipkit/state.json` (do not run `adhd` and `caveman` at the same time — they pull formatting in opposite directions).

### `focus` *(default)*

Lightweight built-in style with zero extra skill overhead:

- Lead with the answer or current status in 1–2 lines.
- Show progress clearly (e.g., `Stage 02 Design — Gate pending`).
- Ask **one decision per question**, always leading with a recommended default and a short why.
- Use short scannable bullets and compact tables instead of walls of prose.
- End every stage with a crisp gate summary and explicit next action.

### `adhd`

Strict ADHD-shaped pacing, built in. For the fuller version, start the **`i-have-adhd`** skill yourself; it is manual-only, so the agent cannot load it:

- Lead every reply with **one concrete next action** (command, path, or step), not preamble.
- Number bounded multi-step tasks, restate `Step N of M` across turns, and give specific time estimates.
- Suppress tangents, cap lists to 5 items, make wins visible, and end with a <2-minute next step.
- Still pauses at interviews and gates; written documents in `docs/` remain complete and formal.

### `caveman`

Ultra-low-token terse mode (loads installed **`caveman`** skill when present):

- Drop greeting, hedging, filler, and recap — cuts ~40–60% of chat output tokens.
- Keep every technical fact, negation, file path, command, and code block verbatim.
- Still pause at interviews and gates; written documents in `docs/` remain normal, formal prose.

### `standard`

Clear, conventional engineering prose with normal transitions and context explanations.
