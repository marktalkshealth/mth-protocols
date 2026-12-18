> **Dec 18 2026 (afternoon) — 3 photo cookbooks on the preview. NOT LIVE.** Same branch. New products book-desserts (Over-the-Top Desserts, 44,
> draft $19/was $29) and book-savory (Over-the-Top Comfort Food, 31, draft $19/was $29) in mth-checkout + all 3 deliver.ts; book-comfort now the
> rebuilt 20-recipe gluten-free, cooking-spray Weight Loss Comfort Food (PDF replaced in cookbooks-src). Source + builder + page/media scripts in
> `cookbooks-src/indulgent/` (build.py, web/gen_pages.py, web/media.py). mth-site: 2 new landing pages, new comfort page + media, shelf cards.
> To go live, add to the list above: upload `book-desserts/Over-the-Top-Desserts.pdf` and `book-savory/Over-the-Top-Comfort-Food.pdf`
> and the new `book-comfort/Weight-Loss-Comfort-Food.pdf` to `course-files`. 10 chapter-opener photos are still colour panels.

> **Dec 2 2026 — Cookbooks (PDF sales). LIVE.** Published by hand to mth-site (f5d8c4f), NOT in `www/` here:
> `cookbooks/` (index = shelf + "My cookbooks" downloads + coming-soon waitlists via `mth_waitlist` → tag `waitlist:book-*`;
> `anti-cancer-diet.html` landing page; `thanks.html` return page; `cookbooks.css/js`), `media/cookbooks/anti-cancer/`,
> cookbook card on `guide/cancer.html` (via `guide/build-guides.py`, `book=` per guide), a Cookbooks card on `account.html`,
> and `login.html` now accepts `next=/cookbooks/...`.
> Backend: `mth_enrollments_product_check` now also allows `^book-[a-z0-9-]{2,30}$`. `mth-checkout` v20 (source here) adds
> product `book-cancer` ($19, returns to `cookbooks/thanks.html`). Purchases use the normal enrollment flow (mth-confirm /
> webhook, guest accounts, CRM sync tag `mth-book-cancer-customer`). The PDF lives in the PRIVATE `course-files` bucket at
> `book-cancer/The-Anti-Cancer-Diet.pdf`; owners download through a signed URL (policy "course members read their course files").
> `claude-upload` v3 (not in this repo) can write `book-*/*.pdf` into `course-files` with a short-lived claude_upload_tokens token.
> New book = add a product in mth-checkout + `MTH_BOOKS` in `cookbooks/cookbooks.js` + upload its PDF + a landing page.
> Mark's own main admin account was given book-cancer (source admin) for testing.

> **Dec 17 2026 (night) — 3 cooking-channel cookbooks + free recipe pack. BUILT, NOT LIVE.** Branch `cookbooks-cooking-channel` here and in mth-site.
> Books (source + PDFs in `cookbooks-src/`, rebuild with `python3 build.py`): book-protein (The High-Protein Dessert Book, 17 recipes),
> book-fiber (Gut-Friendly Desserts, 16, gluten-free), book-comfort (Weight Loss Comfort Food, 14). Draft price $12 (was $19), needs Mark's OK.
> Recipe photo slots are colour panels until Mark films the recipes (stills from his cooking videos go into build.py `recipe_page(photo=)`).
> Free pack: guide/treats (mth-site) + `mth-guide` v5 source here (adds `treats`), keyword SQL in `supabase/pending/recipe_keyword.sql` (inactive).
> To go live: merge mth-site branch; deploy mth-checkout, mth-confirm, mth-stripe-webhook, mth-guide from this branch; upload the 3 PDFs to
> `course-files` at `book-*/…pdf`; Mark turns on the RECIPE keyword.
> **Dec 18 2026:** 2 more free packs, one per dessert book: guide/protein-desserts (5 High-Protein Desserts -> book-protein, keyword PROTEIN)
> and guide/gut-desserts (5 Desserts Your Gut Will Love -> book-fiber, keyword FIBER). Built by `build.py` (PACKS), added to `mth-guide` GUIDES,
> keywords in `supabase/pending/dessert_keywords.sql` (inactive). Same branch, still not live.

# Mark Talks Health — how Claude runs the growth system

> **Nov 14 2026 (evening) — SEO pass, published by hand to mth-site (cc1b35f), NOT in `www/` here:** canonical + og:url + absolute og:image +
> twitter card on 12 public pages; JSON-LD Organization/WebSite (home) and Course + Offer $97 USD (gut/diabetes/glp1); `llms.txt` for AI agents;
> quiz pages added to the sitemap; `assets/blog-render.mjs` fetchPosts has a 6 s timeout and `withBackup()` keeps a 30-day last-good copy of
> each blog page and the sitemap in the Cloudflare edge cache, so a slow database no longer hangs /blog/ or /sitemap.xml.

> **Nov 14 2026 — BACKGROUND JOBS PAUSED (Supabase free-plan Disk IO budget ran out; the database was too slow to query).**
> At Mark's request the cron "tick" of `mth-social` (v3), `mth-meta` (v8) and `mth-mail` (v12) now returns `{paused:true}` at once
> (a `CRON_PAUSED = true` constant at the top of each function). Admin screens, test sends, unsubscribes and Resend webhooks still work.
> The pg_cron jobs themselves still fire (could not reach SQL to unschedule them); each call is now a no-op.
> To resume: set `CRON_PAUSED = false` and redeploy each (mth-mail's live source: fetch with get_edge_function — it is not in this repo).
> `mth-meta` no longer hard-codes Mark's two login addresses: extra test addresses go in the `MTH_SKIP_EMAILS` secret (comma separated);
> the `mth_admins` table is still used. Next planned work: 4 comment keywords (GUT, SUGAR, GLP1, HEAL) → matching quiz → per-quiz
> email series → matching course. Needs a "starts when they take quiz X" email trigger (mth-assess / mth_join only know list_join today).

> **Synced (Oct 24 2026):** `www/` (plus gut/sugar/glp1/hub, shared/, site/) now matches the live
> `marktalkshealth/mth-site` repo. A dry run of `tools/publish_site.sh` reproduces the live site exactly,
> except the Library (library.html, assets/library.*, assets/admin-library.js and 3 lines in admin.html),
> which is intentionally unpublished until `supabase/pending/mth_library.sql` is applied.
> RULE: edit here on `own-site-mvp`, then publish. Never edit mth-site directly. Before publishing,
> dry-run into a copy of mth-site and check `git status` shows only the changes you expect.
> `supabase/functions/mth-assess/` matches the deployed function (version 11).

> **WARNING (Nov 2 2026):** the live `mth-site` repo now has many changes that are NOT in `www/` here
> (newer admin tools, blog images, email images, functions/unsubscribe.js and more). Do NOT run
> `tools/publish_site.sh` until `www/` is synced back from mth-site, or it will wipe those changes.
> The Facebook-style Community app was published by hand (mth-site f18a52e) and then taken back off
> at Mark's request (mth-site 801bb80). That work lives on branch `community-feed` here.

> **Nov 3 2026:** Talk to Your Doctor (`shared/doctor.js` → live `media/shared/doctor.js`) was published by hand to
> mth-site (cfb1f6e): a `<div id="docTalk">` inside `.hc-risk-row` plus a script tag in gut/sugar/glp1. Here, only the
> script tag was added (these app copies are behind live); the module inserts itself under the risk panel if the div is missing.

> **Nov 3 2026 (later):** published by hand to mth-site (17db163): `start.html` = the Meta ad landing page
> (marktalkshealth.com/start, neutral URL on purpose; the 7-question gut quiz is the first thing on screen, `data-source="start"`),
> the weekly email signup (`MTH.newsBox` in mth.js: top of the public footer for signed-out visitors, under every blog article and
> on the blog front page via `assets/blog-render.mjs`), and cache versions 202611031700. NOT in `www/` here.
> `mth-meta` (v7, source now in `supabase/functions/mth-meta/`) also sends neutral custom events mth_signup / mth_account /
> mth_order next to Lead / CompleteRegistration / Purchase (Meta can block standard-event optimisation for health accounts);
> its cron now runs every 15 minutes.
> Also live (mth-site 87b345a): the gut / diabetes / GLP-1 quiz results end with the matching protocol offer
> (`$147` → `$97`, `MTH.buy`), guarantee and sales-page link (`assets/quiz.js` full()). DECISIONS (Mark, Nov 3): the ad freebie is the gut quiz; the homepage keeps
> app demo → Healing Assessment (no change); ads never point at the homepage.

> **Nov 13 2026 — own "Metricool" (auto-post + comment auto-DMs). LIVE since Nov 12 2026 23:23 Central, both switches OFF.**
> Database: migration `supabase/migrations/20261113040000_mth_social_autopost.sql` applied. Edge function `mth-social` v1 deployed
> (`verify_jwt=false`; it checks the cron secret / admin itself). Source: `supabase/functions/mth-social/` (`core.ts` = the engine, no
> Supabase imports so it runs under test; `index.ts` = HTTP + database). Tests: `supabase/tests/mth-social.test.ts`
> (`node --experimental-strip-types`, 17 checks against a fake Instagram/Facebook/YouTube).
> Site (mth-site afdfe04, published by hand, NOT in `www/` here): `assets/admin-social.js` (Social → "Auto-post & DMs"), the Auto-post
> tick box in `assets/admin-studio.js`, the extra tab in `assets/admin-hub.js`, script tags in `admin.html`.
> Still to do by Mark: connect Meta (system-user token) and optionally YouTube on that screen, then flip the switches.
> **Nov 13 2026 (later) — the testing lab. LIVE.** Migration `20261113050000_mth_social_lab.sql` applied; `mth-social` v2 deployed
> (verified byte-identical to `supabase/functions/mth-social/` here: `index.ts`, `core.ts`, `lab.ts`). Site: mth-site `assets/admin-lab.js`
> (Social → "Tests & results"), published by hand, NOT in `www/`.
> `lab.ts` runs inside the same 2-minute tick, at most every 15 minutes, read-only: lists every post on Instagram / the Facebook Page /
> YouTube (hand-posted too) into `mth_social_items`, records numbers by age in `mth_social_snapshots` (every 30 min for 6 h, hourly to
> 48 h, 6-hourly to 14 d, daily to 60 d), stores comments in `mth_social_comments` (`tone` is empty: AI tone-grading costs money and
> needs Mark's go-ahead). `mth_lab_items(p_hours, p_days)` returns each post's numbers at a fixed age; the screen does the statistics
> (Mann-Whitney, checked against scipy). Experiments: `mth_experiments`; a post is in a test via `experiment_id` + `variant` on
> `mth_social_items` (and on `mth_posts` before it goes out). Retired platform metrics are remembered in `poll_state.lab_bad` and skipped.
> Not built: thumbnail A/B (YouTube Studio's own Test & Compare does this; the API can't read thumbnail click-through), paid-ad tests
> (ad spend is already on the Paid ads screen via `mth-meta`), AI comment tone.
> How it works: pg_cron `mth-social-tick` calls the function every 2 minutes, only while `mth_social_settings.enabled` or `.dm_enabled`.
> Posts: only `mth_posts.auto_publish = true`, status ready/scheduled, `publish_at` within the last 24 h → Instagram + Facebook Page
> (one Meta system-user token; the Page token is kept in Vault as `mth_social_fb_page_token`). Per-platform result in `mth_posts.publish_state`.
> NEVER write `publish_state` from a screen or a session (a stale copy can make a post go out twice); use the function's `retry` action.
> Claude sessions must not set `auto_publish`, flip the switches, or add keywords on their own: those are Mark's to do in the admin.
> Comments: polled (Instagram comment webhooks need App Review), keywords in `mth_dm_keywords`, one answer per comment in `mth_dm_log`.
> NOT included, on purpose: YouTube uploads (Google locks uploads from an unaudited API project to private) and TikTok (private until
> TikTok audits the app) → those two still go by hand / Metricool. Media must be a public https link; the `social-media` bucket takes
> files up to 50 MB on the free Supabase plan (longer videos need Cloudflare R2 or Supabase Pro — not decided).
> UNTESTED AGAINST THE REAL PLATFORMS: first live post and first live DM are the real test. Two things to watch: whether Meta allows the
> private reply at Standard Access (Instagram should; Facebook Messenger may ask for App Review), and Facebook Reels processing errors
> that arrive after the publish call.

This file is for Claude (any session) working on Mark's business. It describes the
system on branch `own-site-mvp` and how to operate it safely.

## Where things live
- **Site** (static, `www/`): homepage, protocols, sales pages (`gut.html`, `diabetes.html`, `glp1.html`),
  sign-in, courses (`course.html?p=`), apps (`app.html?p=`, which load `gut/`, `sugar/`, `glp1/`),
  Healing Hub (`community.html` → `hub/`), admin (`admin.html`).
- **Test link:** https://raw.githack.com/marktalkshealth/mth-protocols/own-site-mvp/www/index.html
- **Supabase project:** `oihefcsonqjeicelezln` (Postgres + auth + storage + edge functions).
- **Edge functions:** `mth-checkout`, `mth-confirm`, `mth-stripe-webhook` (Stripe, test mode unless `ALLOW_LIVE=true`),
  `mth-sync` (email service sync + status), `mth-hook` (leads in from ManyChat/Zapier, needs `HOOK_SECRET`),
  `mth-thumbs` (admin-only AI thumbnail maker → Google image model, needs `GEMINI_API_KEY`; files in private bucket `mth-thumbs`, screen `assets/admin-thumbs.js`).
  Source in `supabase/functions/` (the shared email code is `_shared/sync.ts`, copied into each function as `sync.ts`).

## Data (all admin-only unless noted)
| Table | What |
|---|---|
| `mth_enrollments` | who owns which protocol (`gut`, `sugar`, `glp1`); `active=false` = access removed |
| `mth_contacts` | CRM: name, tags, stage override, list opt-in, first_touch (utm) |
| `mth_notes`, `mth_tasks` | CRM notes timeline and follow-up tasks (tasks may have no email = Mark's own to-do) |
| `mth_progress` | course lessons done + quiz scores per member |
| `mth_app_state`, `gut_protocol_state` | members' app plans (Diabetes/GLP-1, and Gut) |
| `mth_events` | conversion events: visit, list_join, signup, checkout, purchase (with utm) |
| `mth_posts` | Social Studio: posts with status idea → script → filmed → edited → ready → scheduled → posted |
| `mth_lesson_media` | video / ebook link per lesson (members-only) |
| `mth_sync_log` | what was sent to Kit / Resend / MailerLite / webhook |

Useful read-only queries with the Supabase MCP (`execute_sql`):
- Pipeline and people: `select * from public.mth_admin_crm()` only works as an admin user; from SQL use the tables directly, e.g.
  `select stage, count(*) from mth_contacts group by 1`, or join `auth.users` → `mth_enrollments` → `mth_progress`.
- Conversions by post: `select utm->>'utm_content' post, event, count(*) from mth_events where created_at > now()-interval '30 days' group by 1,2`.
- Posts pipeline: `select id,title,status,publish_at,platforms from mth_posts order by publish_at nulls last`.

## What Claude may do on its own
- **Draft content:** insert `mth_posts` rows with `status='idea'` or `'script'` (title, hook, script, caption, hashtags, cta,
  pillar, product, link_page, platforms). Never set `scheduled`/`posted` — Mark reviews and schedules in Metricool.
- **Create follow-up tasks** in `mth_tasks` (e.g. at-risk customers, new sign-ups who haven't bought, testimonial asks).
- **Add CRM notes** in `mth_notes` summarising what the data shows.
- Report numbers (sales, funnel, top posts) back to Mark.

## What needs Mark
- Anything that sends email to customers, changes prices, issues refunds, removes access, switches Stripe to live,
  changes the domain, or touches `main` / LearnWorlds.
- Publishing: posts go out through Metricool (Studio → Export for Metricool → Metricool Planner → Import).

## Brand voice for drafts
Warm, plain, confident; first person ("I"). Mark lost 100 lbs and healed his gut with the 7 steps:
fasting & cleanse, meditation & journaling, keto & broths, cardio & strength, music & spirit, sleep & clean air, nature & sun.
Lead with gut health. Educational, not medical claims; no "cures"/"treats disease". Hooks under ~12 words.
Formats: Reels/TikTok/Shorts 9:16, Instagram feed 4:5, YouTube 16:9. CTA pattern: "Comment GUT and I'll send you the link".
