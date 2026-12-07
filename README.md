<p align="center"><img src="assets/logo.png" width="96" alt="FluxSocial"></p>

# FluxSocial for AI agents

Make social posts and animated promo videos for a small business by chatting with your AI
assistant, then post them to Instagram and TikTok at the best time.

> "Make a 15-second promo: 2 lattes for $9 this weekend, and post it Saturday morning."

This repo holds the FluxSocial **skill** and the plugin files that connect your agent to the
hosted **FluxSocial MCP server** (`https://www.fluxsocial.app/api/mcp`). You sign in with
FluxSocial in your browser, so there's no API key to paste. New accounts get free credits.

## What your agent can do

- **Posts:** captions, hashtags and the image, in the business's own brand voice
- **Promo videos:** animated text videos for offers, prices and openings, changed by asking
  ("make the price bigger"), plus AI video clips
- **Publishing:** post now, schedule, or pick the best time from the business's own results
- **Planning:** a week of drafts to review and approve
- **Brand profile:** researched from the business's website and Instagram, saved once

It always asks before posting anything public.

## Install

**Claude Code**

```bash
claude plugin marketplace add fluxsocial-app/agent
claude plugin install fluxsocial@fluxsocial
```

or only the MCP server:
`claude mcp add --transport http fluxsocial https://www.fluxsocial.app/api/mcp`

**Any agent that reads skills** (Claude Code, Codex, Cursor, Gemini CLI, OpenClaw, Hermes and
more)

```bash
npx skills add fluxsocial-app/agent
```

**Gemini CLI**

```bash
gemini extensions install https://github.com/fluxsocial-app/agent
```

**Codex**

```bash
codex mcp add fluxsocial --url https://www.fluxsocial.app/api/mcp
codex mcp login fluxsocial
```

**Cursor**:
[one-click install](cursor://anysphere.cursor-deeplink/mcp/install?name=fluxsocial&config=eyJ1cmwiOiJodHRwczovL3d3dy5mbHV4c29jaWFsLmFwcC9hcGkvbWNwIn0=),
or add [`mcp.json`](mcp.json) to your MCP settings.

**claude.ai, Claude Desktop, ChatGPT**: Settings → Connectors → add a custom connector with
`https://www.fluxsocial.app/api/mcp`.

**No MCP?** The skill falls back to the REST API with a key from
https://www.fluxsocial.app/settings/api-keys, read from the `FLUX_API_KEY` environment
variable. See [the API reference](skills/fluxsocial/references/rest-api.md).

## What's in here

| Path | For |
| --- | --- |
| `skills/fluxsocial/SKILL.md` | The skill: when to use FluxSocial, the main flows and the rules |
| `skills/fluxsocial/references/rest-api.md` | REST endpoints, for agents without MCP |
| `.claude-plugin/` | Claude Code plugin and marketplace |
| `.mcp.json`, `mcp.json` | The MCP server for Claude Code plugins and other clients |
| `.cursor-plugin/` | Cursor plugin |
| `gemini-extension.json` | Gemini CLI extension |
| `claude-directory/` | The plugin listed in Claude's directory: captions and publishing with your own media, on `https://www.fluxsocial.app/api/mcp/publish` |
| `openai-plugin/` | The ChatGPT and Codex plugin directory package; `python openai-plugin/build.py` makes the ZIP |

## Links

[Website](https://www.fluxsocial.app) ·
[Developer docs](https://www.fluxsocial.app/developers) ·
[Pricing](https://www.fluxsocial.app/pricing) ·
[Privacy](https://www.fluxsocial.app/legal/privacy)

MIT licensed. The FluxSocial service has its own
[terms](https://www.fluxsocial.app/legal/terms).
