# Communication Styles

ShipKit separates **how the agent chats with you** from **how it writes project documents**.

- **Chat** follows `chatStyle` in `.shipkit/state.json`.
- **Documents** (`docs/**`) are **always complete, structured, and formal**, regardless of `chatStyle`.

## Styles

### `focus` *(default)*

Designed to keep momentum high and cognitive load low (ADHD-friendly; pairs well with `i-have-adhd`):

- Lead with the answer or current status in 1–2 lines.
- Show progress clearly (e.g., `Stage 02 Design — Gate pending`).
- Ask **one decision per question**, always leading with a recommended default and a short why.
- Use short scannable bullets and compact tables instead of walls of prose.
- End every stage with a crisp gate summary and explicit next action.

### `caveman`

Ultra-terse mode (pairs with `caveman` skill):

- Drop filler, pleasantries, and long transitions.
- Keep every technical fact, file path, command, and decision intact.
- Still pause at interviews and gates; still write formal documents under `docs/`.

### `standard`

Clear, conventional engineering prose with normal transitions and context explanations.
