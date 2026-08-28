# Wendy Telegram — Gen 0 bootstrap (`wendy-telegram`)

> [!IMPORTANT]
> **Canonical name: `festo-private-genesis`.** The earliest working version
> of the "Wendy" assistant — Telegram → Anthropic Agent SDK session
> (`client.beta.sessions`) → reply. No memory system, no tools, no
> OpenCode. Deployed standalone on Railway, own bot token, own everything.
>
> **Not connected to anything else in the ecosystem today.** It's the
> ancestor `festo-private-backend` (GitHub: `wendy-prototype`) grew out of,
> not a live dependency of it. Full ecosystem map: see `festo-docs`
> (GitHub: `festo-handoff`) §0.

## What this is

69 lines, `main.py`: a Telegram bot (`python-telegram-bot`, webhook mode)
that creates one Anthropic Agent SDK session per Telegram user id and
streams the agent's reply back. `WENDY_AGENT_ID` / `WENDY_ENV_ID` point at
an Agent SDK-hosted agent — the actual "Wendy" logic lived server-side on
Anthropic's infrastructure, not in this repo.

## Status

Historical. Superseded first by `festo-private-backend`'s OpenCode-based
architecture, then further by that VPS's persistent `opencode serve`
setup. Kept for lineage, not run.
