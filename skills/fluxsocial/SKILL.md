---
name: fluxsocial
description: Make and publish social media content for a small business with FluxSocial. Writes Instagram and TikTok captions and hashtags in the business's brand voice, makes the post image, cuts vertical 9:16 Reels from real clips and photos, makes animated promo videos (offers, prices, openings) and AI video clips, and posts or schedules them at the best time. Use when the user wants posts, a Reel or promo video, a week of content, or to publish or schedule to Instagram or TikTok for their business.
license: MIT
compatibility: Needs network access to https://www.fluxsocial.app and a FluxSocial account (free credits to start).
metadata:
  homepage: https://www.fluxsocial.app/developers
  mcp-url: https://www.fluxsocial.app/api/mcp
---

# FluxSocial

FluxSocial makes social content for a small business and publishes it to the business's own
Instagram and TikTok. It knows the business: its brand profile, past posts ("Content DNA") and
best posting times.

## Connect: MCP first, REST second

1. **MCP (preferred).** If the `fluxsocial` tools (`list_businesses`, `generate_content`, ...)
   are available, use them. If they are not, ask the user to add the remote MCP server
   `https://www.fluxsocial.app/api/mcp` to their client. It signs in with OAuth in the
   browser, so no key is ever pasted into chat.
   - Claude Code: `claude mcp add --transport http fluxsocial https://www.fluxsocial.app/api/mcp`
   - Codex: `codex mcp add fluxsocial --url https://www.fluxsocial.app/api/mcp`, then
     `codex mcp login fluxsocial`
   - Gemini CLI: `gemini extensions install https://github.com/fluxsocial-app/agent`
   - claude.ai / ChatGPT: Settings → Connectors → add a custom connector with that URL.
2. **REST API (when MCP isn't possible).** Use `https://www.fluxsocial.app/api/v1` with
   `Authorization: Bearer $FLUX_API_KEY`. Read the key from the environment. Never ask the
   user to paste it into the conversation, and never print it. If it isn't set, tell the user
   to create one at https://www.fluxsocial.app/settings/api-keys and put it in their agent's
   environment as `FLUX_API_KEY`. Endpoints: [references/rest-api.md](references/rest-api.md).

## Rules

- **Ask before anything goes public.** Show the caption, image or video and the target account,
  and get a clear yes before `post_content`, `schedule_content` or `approve_posts`. A live post
  can't be unsent.
- **Credits cost money.** Text is 5-20 credits, an image 50, an animated text video 400-600, an
  AI video clip 1,200. Call `preview_cost` before videos, and say the cost. On "out of
  credits", relay the tool's message as it is.
- **Use the business, don't interview the user.** Call `list_businesses` and `list_accounts`
  in parallel first. If there is one business or one account, use it without asking. If the
  brand profile is thin, call `research_business` with what the user said (name, website,
  Instagram handle) instead of asking them to describe their business.
- **Save brand facts once** with `update_business_profile` (voice, audience, rules such as
  things never to show, language, time zone). Don't repeat them in every prompt.
- **Long jobs are async.** Videos return an `operationId`. Poll `check_video_status` every
  10-15 seconds until `completed`, then share `videoUrl`.
- **No account connected?** The response includes a connect link. Offer it once.

## Flows

### A post with an image

1. `list_businesses` + `list_accounts` (parallel).
2. `generate_content` with `prompt`, `businessId`, `contentFormat: "IMAGE"`. Use
   `suggestionCount: 2` for a quick post. Show the suggestions; the user picks one.
3. `generate_image` for the chosen suggestion (it uses the suggestion's own picture brief).
   Wait for it to succeed before posting.
4. Confirm, then `post_content` now or `schedule_content`. For "at the best time", call
   `get_optimal_time` (it can run alongside step 3) and pass its `scheduledDateTime`.

### A Reel or promo video (real clips, offers, prices, openings, menus)

1. `generate_kinetic_video` with `businessId` and a `prompt` that has every fact to show
   ("2 lattes for $9 this weekend, Sat-Sun 8-12"). Or pass `sourceUrl` (a product or website
   page) and it reads the facts and pictures from it. For a vertical 9:16 Reel of a place, event,
   food or product, pass up to 6 public clip links in `videos` — or let it pick clips and photos
   from `sourceUrl` and the connected account automatically. With too little real footage it
   renders an animated promo video instead. 5-30 seconds, 9:16 by default.
2. Poll `check_video_status`. Share the video.
3. Changes: `edit_kinetic_video` with one plain instruction ("make the price bigger"). It
   returns a new `operationId` to poll. 100 credits.

Use `generate_video` instead only for real-looking footage (people, products, scenes).

### A week of posts

1. `plan_week` for the business. It writes captions, images and time slots into a review
   queue.
2. `get_review_queue`, show the drafts, then `approve_posts` with the ones the user approves
   (approving schedules them).

### The user's own photo or video

`upload_media` with an HTTPS link (Drive, Dropbox, any public URL), `businessId`, `caption` and
`contentFormat`. Free. Then post or schedule as above. TikTok takes video only.

## Limits

10 content generations and 5 images an hour, 60 other calls an hour. Errors say what to fix:
read them before retrying. Platforms: Instagram (feed, carousel, reel, story) and TikTok
(video).
