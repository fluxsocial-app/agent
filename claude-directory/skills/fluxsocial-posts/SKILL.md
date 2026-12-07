---
name: fluxsocial-posts
description: Write and publish social media posts for a small business with FluxSocial. Writes Instagram and TikTok captions and hashtags in the business's brand voice, pairs them with the owner's own photos and videos, and posts or schedules them at the best time. Use when the user wants captions, a week of posts, or to publish or schedule a post to Instagram or TikTok for their business.
license: MIT
---

# FluxSocial posts

FluxSocial writes social posts for a small business and publishes them to the business's own
Instagram and TikTok. It knows the business: its brand profile, past posts and best posting
times. The media is always the owner's own photo or video.

Use the `fluxsocial` MCP tools. If they aren't connected yet, ask the user to connect
FluxSocial; it signs in with OAuth in the browser. Never ask the user to paste a key or
password into the chat.

## Rules

- **Ask before anything goes public.** Show the caption, the media and the target account,
  and get a clear yes before `post_content`, `schedule_content` or `approve_posts`. A live post
  can't be unsent.
- **Use the business, don't interview the user.** Call `list_businesses` and `list_accounts`
  in parallel first. With one business or one account, use it without asking. When the brand
  profile is thin, or the user names their business, website or Instagram handle, call
  `research_business` with what they said instead of asking them to describe it.
- **Save brand facts once** with `update_business_profile` (voice, audience, words to avoid,
  language, time zone). Don't repeat them in every request.
- **Credits.** Writing captions costs 5-20 credits; posting, scheduling and the user's own
  media are free. `get_credit_balance` shows what's left. When credits run out, relay the
  tool's message as it is.
- **No account connected?** The response includes a connect link. Offer it once.
- **Errors say what to fix.** Read them before retrying.

## Flows

### Post the user's photo or video

1. `list_businesses` + `list_accounts` (parallel).
2. `generate_content` with the user's request, `businessId` and `suggestionCount: 2`. Show
   both captions; let the user pick or edit one.
3. Ask for an HTTPS link to the photo or video (Google Drive, Dropbox, iCloud or any public
   link) if they haven't given one. If they paste an image into the chat, ask them to share it
   as a link instead.
4. `upload_media` with `mediaUrl` (or `mediaUrls` for a carousel), `businessId`, the chosen
   `caption` and `contentFormat` (`IMAGE`, `CAROUSEL`, `VIDEO`, `REEL` or `STORY`). TikTok
   takes video only. It returns the suggestion to post.
5. Show the final post and confirm. Then `post_content` now, or `schedule_content` for later.

### At the best time

Call `get_optimal_time` with the `businessId` (and `accountIds` to narrow it to the target
accounts), then pass its `scheduledDateTime` to `schedule_content`. `check_post_status` shows whether a post went out;
`cancel_scheduled_post` stops one that hasn't.

### A week of posts

1. Call `generate_content` three times in parallel with `suggestionCount: 2` and three
   different angles for the week (or around the user's theme).
2. Show the options as a short list (title and first line) and let the user pick one per post.
3. For each, get a photo or video link, `upload_media` it with the caption, and offer to
   schedule it at `get_optimal_time`. Schedule nothing before the user confirms.

### Drafts from the FluxSocial app

`get_review_queue` lists drafts waiting for approval. Show them, then call `approve_posts`
with the ones the user approves; approving schedules them.

## Platforms

Instagram (feed post, carousel, reel, story) and TikTok (video).
