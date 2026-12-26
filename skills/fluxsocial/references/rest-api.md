# FluxSocial REST API

Base URL `https://www.fluxsocial.app/api/v1`. Every call sends
`Authorization: Bearer $FLUX_API_KEY` (read it from the environment, never paste it) and JSON
bodies. Full reference: https://www.fluxsocial.app/developers

```bash
curl -s https://www.fluxsocial.app/api/v1/businesses \
  -H "Authorization: Bearer $FLUX_API_KEY"
```

## Businesses and accounts

| Method | Path | What it does |
| --- | --- | --- |
| GET | `/businesses` | Businesses with their brand profile and whether they can publish |
| PATCH | `/businesses/{id}` | Save the brand profile (description, brandVoice, targetAudience, valueProposition, contentRules, contentLanguage, timeZone) |
| POST | `/research` | `{ businessId, hints? }` (name, city, website, Instagram handle): research the business on the web and fill its profile (30-90 s) |
| GET | `/accounts` | Connected Instagram and TikTok accounts: `id`, `platform`, `username` |

## Content

| Method | Path | What it does |
| --- | --- | --- |
| POST | `/content` | `{ prompt, businessId, contentFormat?, suggestionCount?, language? }` → `suggestions[]` with `id`, `title`, `body`, `tags`. Formats: IMAGE (default), VIDEO, CAROUSEL, REEL, STORY, TEXT. 5-20 credits |
| GET | `/content/{id}` | One suggestion, with its images |
| POST | `/content/{id}/image` | `{ imageIndex?, customPrompt?, aspectRatio? }` → `imageUrl`. 50 credits |
| POST | `/content/upload-media` | `{ mediaUrl, businessId, caption, contentFormat, mediaUrls? }`: the user's own photo or video. Free |

## Video

| Method | Path | What it does |
| --- | --- | --- |
| POST | `/video/kinetic` | Reel from real clips/photos or animated text video. `{ businessId, prompt or sourceUrl, videos? (up to 6 URLs), durationSeconds? (5-30), aspectRatio?, videoType? }` → `operationId`. 400-600 credits |
| POST | `/video/kinetic/{operationId}/edit` | `{ instruction }` → a new `operationId`. 100 credits |
| POST | `/video` | AI footage clip → `operationId`. 1,200 credits |
| GET | `/video/{operationId}` | Progress; `status` is `completed` with a `videoUrl` when ready. Poll every 10-15 s |

## Publishing (always confirm with the user first)

| Method | Path | What it does |
| --- | --- | --- |
| POST | `/content/{id}/post` | `{ targets: [{ accountId, platform }] }`: post now |
| POST | `/content/{id}/schedule` | `{ scheduledFor (ISO 8601), targets }`: posts within about 2 minutes of that time |
| GET | `/schedule/optimal-time?businessId=...` | Best time to post → `scheduledDateTime` |
| GET | `/content/{id}/status` | Where it went live, with post URLs |
| DELETE | `/content/{id}/post` | Cancel a scheduled post |

## Planning

| Method | Path | What it does |
| --- | --- | --- |
| GET | `/calendar/review-queue?businessId=...` | Drafts waiting for approval |
| POST | `/calendar/review-queue` | `{ suggestionIds, action: "approve" or "skip" }`. Approving schedules them |
| POST | `/campaigns` | A goal-driven campaign; week 1 drafts go to the review queue |

## Credits and errors

- `GET /credits/balance`, `GET /credits/cost-preview?type=image|video|text|kinetic_video|kinetic_edit`
- 400 a parameter is missing or wrong · 401 bad key · 402 out of credits (`currentBalance` in
  the body) · 403 the key lacks the scope · 404 not found or not yours · 429 rate limited
- Limits: 10 content generations and 5 images an hour, 60 other calls an hour.
