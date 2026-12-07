![FluxSocial](assets/logo.png)

# FluxSocial

Write social media posts for your small business by chatting with Claude, then publish them
to your own Instagram and TikTok, now or at the best time.

> "Write three posts for this week about our new brunch menu, and schedule them for when my
> followers are online."

## What it does

- **Captions in your brand voice:** titles, captions and hashtags for Instagram and TikTok,
  written from your business's brand profile and in the language you write in.
- **Brand profile:** researched once from your website or Instagram handle, then saved, so you
  don't describe your business every time.
- **Your own photos and videos:** share a link to your picture or clip (Google Drive, Dropbox,
  iCloud or any public link) and it goes out with the caption you picked.
- **Publishing:** post now, schedule, or pick the best time from your own account's results.
- **Review queue:** approve drafts you planned in the FluxSocial app.

Claude always shows you the caption, the media and the account, and asks before anything is
posted. A live post can't be unsent.

## What's in this plugin

| Path | What it is |
| --- | --- |
| `skills/fluxsocial-posts/SKILL.md` | Teaches Claude the FluxSocial flows and rules |
| `.mcp.json` | The hosted FluxSocial MCP server, `https://www.fluxsocial.app/api/mcp/publish` |

The plugin runs no local code, hooks or scripts.

## What it connects to and sends

- It connects to one server, `https://www.fluxsocial.app/api/mcp/publish`, run by FluxSocial.
  You sign in to FluxSocial in your browser with OAuth; no API key or password goes into the
  chat.
- It sends FluxSocial what you ask for: your requests, the captions you choose, details about
  your business that you share, and links to your own photos and videos.
- FluxSocial fetches the media from your links and publishes the posts you approve to the
  Instagram and TikTok accounts you connected in FluxSocial.

How FluxSocial handles your data: [privacy policy](https://www.fluxsocial.app/legal/privacy).

## Requirements

A FluxSocial account (new accounts get free credits) with an Instagram or TikTok account
connected. Writing captions uses credits; posting, scheduling and your own media are free.

## Support

[Developer docs](https://www.fluxsocial.app/developers) ·
[Website](https://www.fluxsocial.app) ·
[Terms](https://www.fluxsocial.app/legal/terms) ·
Issues: https://github.com/fluxsocial-app/agent/issues

MIT licensed. The FluxSocial service has its own terms.
