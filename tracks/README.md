# Tracks

Tracks add stack-specific guidance and skill mappings across all four ShipKit stages. Enable one or more tracks in `.shipkit/state.json` during `/kit:setup`. The Stage 04 checks of each active track are copied into the verifier briefs, so they are required. Items marked **Release** are for `/kit:ship`.

| Track | State key | Use when | File |
|---|---|---|---|
| Web | `tracks.web` | Websites, portfolios, SaaS dashboards, web apps | [web.md](web.md) |
| Mobile (Expo / RN) | `tracks.mobile` | iOS / Android apps built with Expo or React Native | [mobile-expo.md](mobile-expo.md) |
| Figma | `tracks.figma` | Designing in Figma or syncing Figma ↔ code via MCP | [figma.md](figma.md) |
| Backend & DB | `tracks.backend` | REST/GraphQL APIs, auth, Postgres/Supabase schemas | [backend-db.md](backend-db.md) |
