# AI Clone Influencer — Plan & Handoff

> **For a new Claude Code session:** read this file first, then `CLAUDE.md` and `STUDIO_PRODUCTION_BIBLE.md`.
> Everything below is the agreed plan so far (December 2026). Continue from **§10 Next steps**.

---

## 1. Goal

- Build a **personal AI brand**: an AI clone of the owner (face + voice) presenting **AI news and AI content**.
- **Target:** 1,000,000 followers in 6 months.
- **Cadence:** **2 videos every day** (~60/month, ~360 over 6 months), on **YouTube Shorts, Instagram Reels, TikTok and Facebook**.
- **Why:** build an independent brand and income so the owner is not dependent on a 9–5 (layoff risk). Keep the job until the brand earns money; the system must need only minutes a day from the owner.
- **How we make it:** every video is **made with AI** — a **realistic AI clone of the owner** with a **realistic cloned voice (ElevenLabs)**, the owner's **face, motion and gestures (Higgsfield)** — and **edited end to end by Claude**. No filming, no manual editing; the owner only approves.

### Inspiration creators
Creators who publish hundreds of AI-assisted videos a month without a traditional shoot:

| Creator | Instagram |
|---|---|
| Varun Mayya | https://www.instagram.com/thevarunmayya |
| Vaibhav Sisinty | https://www.instagram.com/vaibhavsisinty |
| Nivedan AI | https://www.instagram.com/nivedan.ai |

We create videos with AI **just like these creators**: realistic clone, realistic voice, natural motion, high volume. **Learn from their formats** (fast hooks, one idea per video, daily consistency, volume) — **do not copy** their look, catchphrases, graphics or style. The brand must be clearly the owner's own.

### Honest expectations
1M in 6 months is rare. Volume gives many chances, but **retention (first 3 s) and repeat viewers** decide growth. Track weekly and adjust.

| Checkpoint | On pace if… |
|---|---|
| Month 2 | ~10K followers |
| Month 4 | ~100K followers (1M becomes realistic) |

---

## 2. Brand

- **Niche:** AI — "what's happening in the AI world, every single day."
- **Umbrella (one sentence the audience remembers):** *"AI news, and how to use it for your job, career and business."* Every topic must answer "why does this matter to **you**?"

### Content pillars

| # | Pillar | Examples | Slot |
|---|---|---|---|
| 1 | **AI news** | Model launches, company moves, big announcements | Video 1 "AI Today" |
| 2 | **Interesting tech news** | Chips, robotics, gadgets, big-tech deals | Video 1 |
| 3 | **AI breakthrough research** | New papers and results explained simply ("what this means for you") | Video 1 / 2 |
| 4 | **AI political & policy news** | AI laws and regulation, government AI moves, AI in elections | Video 1 |
| 5 | **AI & jobs** | Which jobs are changing, layoffs and hiring trends, what to do about it | Video 2 |
| 6 | **AI tips & tools** | "This free tool does X", prompts, workflows | Video 2 |
| 7 | **Skills for your career** | Skills that get you hired or promoted in the AI era | Video 2 |
| 8 | **Careers** | Career moves, interviews, switching into AI roles | Video 2 |
| 9 | **AI entrepreneurship** | Building with AI, side hustles, the owner's own journey from 9–5 to brand | Video 2 |

**Weekly mix (14 videos):** 7 × news (pillars 1–4, daily) + 7 × value (pillars 5–9). Suggested value rotation: Mon jobs · Tue tool · Wed skill · Thu career · Fri entrepreneurship · Sat tool · Sun "my journey" (owner's own story — builds the personal brand and loyalty).

**Pillar rules:**
- **Political/policy news:** facts only, neutral, primary sources (government/official texts, major outlets), both sides where relevant; no party endorsements or opinion. One misstep here can get a new account mass-reported.
- **Research:** link the paper; never overstate ("could", "early results") — no hype claims.
- **Jobs & careers:** useful and hopeful, not fear-bait; no specific employment/legal/financial advice presented as guaranteed.
- **Entrepreneurship:** no income claims or "get rich" promises (platforms restrict these).
- Track performance **per pillar** in the weekly review; double down on what grows followers, drop what doesn't.
- **Positioning:** openly an AI version of the owner (also satisfies platform AI-labelling rules).
- **To decide (blocking the template build):**
  1. Brand / handle name (working name is fine)
  2. Brand colour (e.g. electric blue, neon green, orange)
  3. Language: English only, or also Hindi / Tamil versions (same visuals, second voice track = more reach)
  4. First platform focus (suggested: YouTube Shorts + TikTok, cross-post to IG + FB)

---

## 3. Content format (2 per day)

| Slot | Format | Production |
|---|---|---|
| **Video 1 — "AI Today"** | Biggest story of the day in < 60 s (pillars 1–4: AI, tech, research, policy) | Made **same morning** (news is perishable) |
| **Video 2 — Value** | Jobs, tools, skills, careers, entrepreneurship (pillars 5–9) | Made in a **weekly batch of 7** (evergreen) |

**Every video:**
1. **Hook (0–3 s):** the clone on camera with one bold claim/question.
2. **Body:** zero-credit motion graphics — headlines, product screenshots, charts, logos, "AI TODAY" badge, a cut every 1–2 s.
3. **Close:** the clone — "Follow for AI news every day."
4. Fact-checked: every news script keeps its **source links** (a wrong claim hurts a news brand badly).

---

## 4. Tech stack (agreed direction)

| Job | Tool | Notes |
|---|---|---|
| Face (clone on screen) | **Higgsfield** — Soul/character training + talking avatar / lip-sync (candidates: **MAGI-2**, Wan 2.7) | Connected via MCP. Run a MAGI-2 vs Wan head-to-head test first (~20 credits: MAGI ~12.5 + Wan 720p ~7.5) |
| Voice | **ElevenLabs** — Professional Voice Clone | Best realism; ~$22/mo Creator plan (verify current price). New paid service → owner approval required |
| Body visuals | **cinematic-skill engine** (`Moh4696/cinematic-skill`, MIT) — same engine as PSY05 | **0 credits.** Proven in `studio/films/psy05-rich-myth/` |
| Research / scripts | Claude, from primary sources (OpenAI, Google, Anthropic, Meta, Hugging Face blogs; The Verge, TechCrunch) | Keep links per script |
| Editing | **Claude** (see §5) | Owner never opens an editor |
| Posting | Scheduler: **Metricool or Buffer** (~$20/mo, verify) connected to all 4 accounts | Owner connects accounts and approves; see §6 |

### Cost estimate (verify with `get_cost` / estimates before spending)

| Approach | Credits / video | Credits / month (60 videos) |
|---|---|---|
| Clone on screen the whole video | ~20–25 | ~1,300+ |
| **Clone only for hook + close (recommended)** | **~5–8** | **~300–500** |
| One-time setup (training, voice, model test) | — | ~20–30 total |

Plus ElevenLabs (~$22/mo) and scheduler (~$20/mo). **No credits have been spent on this project yet.**

---

## 5. Claude-edited pipeline (to build)

| Step | What Claude does |
|---|---|
| 1. Script | 45–60 s script from verified sources; hook in line 1 |
| 2. Voice | Generate in the owner's ElevenLabs clone |
| 3. Face | Higgsfield talking clips for hook + close, lip-synced to the voice |
| 4. Visuals | Headlines, screenshots, charts, logos, "AI TODAY" badge, cut per sentence |
| 5. Pacing | Punch-in zooms, cuts every 1–2 s, pop/whoosh SFX, progress bar |
| 6. Captions | Large word-by-word captions in brand colour, clear of platform UI (portrait patch already exists: `studio/films/psy05-rich-myth/tools/`) |
| 7. Audio | Music ducked under voice, loudness-normalised per platform |
| 8. Export | 9:16 MP4 per platform + thumbnail, title, caption, hashtags per platform |

**Build first:** a reusable **AI-news editing template** (brand look, captions, badges, transitions) with a placeholder presenter — 0 credits — then swap in the clone when the face/voice are ready.

Reusable pieces already in the repo:
- `studio/films/psy05-rich-myth/` — cinematic-skill scene, Commons fetch wrapper (`fetch.py`), portrait caption patch (`tools/burn.py`, `tools/captions.py`)
- Tools on the dev container (rebuild if the container is new): venv `/home/user/tools/cine-venv` (skia, numpy, pillow, scipy), ffmpeg in `/home/user/tools/ffmpeg-master-latest-linux64-gpl/bin`, Kokoro TTS (placeholder voice) in `/home/user/lemomo-ai/lemo-opuscar/.venv`

### 5a. Editing studio setup (from creator tips the owner collected, Dec 2026)

Sources: an Instagram post (baptisteodonovan, 25 Nov) on visual editors for Claude, and a YouTube Short (AbdulMoizCreator, "How to Edit like a Pro with Claude"). Tool claims (star counts, features) are **unverified** — check each repo before installing.

**Folder structure (adopt):** `studio/ai-brand/`
| Folder | What goes in it |
|---|---|
| `References/` | Notes + links on videos whose style we like (study only — never reuse their footage) |
| `Approved Videos/` | Owner-approved finished edits — Claude learns the house style from these |
| `Editing Style/` | Written style guide: pacing, cut rhythm, caption rules, transitions, SFX |
| `Brand Kit/` | Logo, colours, fonts, intro/outro, "AI TODAY" badge, music list with licences |
| `Raw/` | One folder per video: script, sources, voice, clone clips |
| `Exports/` | Final 9:16 MP4s per platform (gitignored; masters stay out of git) |
| `Tools/` | Editing scripts and templates |
Each folder gets a short README. Personal photos/voice still go in `personal/` (git-ignored).

**Tools:**
| Tool | Job | Status / verdict |
|---|---|---|
| FFmpeg | Cuts, assembly, exports | ✅ Already in use |
| Whisper | Word-level timings so cuts and captions land on the word | ✅ Adopt (ElevenLabs can also return timestamps) |
| Remotion | Titles + motion graphics in code | Evaluate — free for individuals/small teams; company licence needed above a size threshold |
| HyperFrames (HeyGen) | HTML → video, animated overlays, editable by hand | Evaluate vs Remotion; pick **one** |
| yt-dlp | Download reference reels | Only for private style study; respect platform terms and copyright |
| OpenChatCut / OpenFilm | Visual timeline editors that Claude drives | Evaluate later (see below) |
| cinematic-skill engine | Zero-credit documentary visuals | ✅ Already in use (PSY05) |
| Higgsfield (MCP) | Clone, motion, lip-sync | ✅ Already connected |

**Claude skills from a reel ("5 skills → your video editor", david_knowsai) — researched Dec 2026:**

| Skill | Repo / licence | What it does | Fit for us |
|---|---|---|---|
| **Ghost Editor** | github.com/kurbaitaev/ghost-editor · MIT | Raw talking-head video → finished vertical reel: captions kept off the face, B-roll, motion graphics, 7 styles, can reverse-engineer a reference edit | ⭐ **High — test first.** Our clone clips are talking-head footage; this is exactly the hook + body assembly step. Optional Gemini key sends frames to Google — skip it or approve it knowingly |
| **OpenMontage** | github.com/calesthio/OpenMontage · AGPL-3.0 | Full agentic production pipeline: research → script → scene plan → assets → edit → self-review; its `video-edit` skill has ready FFmpeg recipes | **Medium — borrow ideas.** Overlaps with our pipeline; heavy. AGPL is fine for internal use (obligations apply if we distribute/serve the software) |
| **Claude Shorts** | github.com/AgriciDaniel/claude-shorts · MIT | Long video → scored vertical clips with Remotion animated captions | **Low now.** We have no long videos. Revisit if the owner starts podcasts/lives/webinars (repurposing). GPU recommended (this container has none) |
| **FFmpeg Skill** | several; most complete: github.com/kajisho5/ffmpeg-skill | FFmpeg recipes + self-check of output | **Low.** Claude already drives FFmpeg directly; optional reference only |
| **Higgsfield** | MCP (connected) | Clone, motion, lip-sync | ✅ Already in use |

Rule: read every skill's files before installing (skills are instructions Claude follows); install into the project, not globally, and log the choice in this plan.

**Growth tactic seen in these posts:** "Comment KEYWORD and I'll DM you the link/cheat sheet" — these reels get 1,000+ comments (comments push reach). Plan: use it on tool/skill videos (pillar 6–7) with a free resource (e.g. a PDF cheat sheet); DM auto-reply via an Instagram-approved tool (e.g. ManyChat). Owner sets up and approves; Claude writes the resources.

**Format note:** "N tools/skills that turn Claude into X" is itself a proven Video 2 format for our tips pillar.

**The valid point in the tips:** editing "blind" (render the whole video, then fix) is slow and costs Claude usage. Fixes:
1. **Preview before full render** — Claude already renders still frames and low-res drafts first (PSY05 workflow); keep this as a rule.
2. **A visual timeline the owner can tweak** (OpenChatCut / OpenFilm / HyperFrames studio): owner drags a clip instead of asking for a re-render. Test one during setup; adopt only if it works headless in this cloud environment or on the owner's computer.

**Agent Reach** (github.com/Panniantong/Agent-Reach, MIT) — evaluated Dec 2026: CLI that lets an agent read X, Reddit, YouTube (subtitles/transcripts), GitHub, LinkedIn jobs, Instagram/Facebook (experimental) etc. Login channels copy the owner's browser login cookies.
- **Verdict: not needed now.** News research uses primary sources (company blogs, arXiv, official sites) via web search/fetch — more accurate than social feeds.
- **Maybe later, limited:** no-login channels only (YouTube transcripts, GitHub, Reddit) for trend research, run on the owner's computer.
- **Never** connect the brand's own Instagram/TikTok/X/Facebook accounts to scraping tools (platforms ban automation; risk to the brand accounts). If a login is ever needed, use a secondary account.
- In this cloud environment it would also need network-allowlist approval for each site.

---

## 6. Posting system

- Daily: Claude delivers finished videos + per-platform captions/hashtags → **owner approves (≈2 min/day)** → scheduler posts at best times on all 4 platforms.
- **Claude never publishes** (standing rule in `CLAUDE.md`). The owner keeps the final approval; the scheduler does the posting.
- Label every video as AI-generated on each platform (YouTube, TikTok, Instagram, Facebook all require it for realistic AI content).

---

## 7. Weekly operating rhythm (protects Claude usage — a limited resource)

| When | Work |
|---|---|
| Once a week (1 session) | Batch 7 evergreen videos (Video 2 slot) + plan topics |
| Each morning (short session) | 1 "AI Today" video from that day's top story |
| Weekly review | Retention, follows per video, best hooks → adjust formats |

---

## 8. Owner inputs

- ✅ **Images: DONE.** The owner has generated all his images, including the 6 launch frames (§11). **Do not ask the owner for more photos or bring up photo requirements.**
- **Voice:** a 1–2 min recording for the first test / ElevenLabs Instant clone; ~30+ min later for the Professional clone.
- Brand / handle name, brand colour, language(s), first platform (§2).
- Approvals: Higgsfield test (§11), ElevenLabs plan, scheduler choice.

Personal images/voice go in **`personal/`** (git-ignored) and are never committed.

---

## 9. Standing rules (from `CLAUDE.md` — apply here)

- Never spend Higgsfield credits or add paid services without explicit owner approval; **quote first** (`get_cost: true` / estimate tools). Owner's earlier guideline: ~10–20 credits per video.
- Never publish anything; deliver to the owner for approval.
- Finished episodes get the full publishing package (Bible §K): thumbnail, vertical cover, 3 titles, description, exactly 5 hashtags, tags, metadata.
- Treat Claude usage as limited: reuse tools, batch renders, no unneeded redesigns.
- Committed files < 50 MB; videos are not auto-committed in `final_videos/`.
- Don't put private owner info into external services.
- Develop on branch `claude/eager-volta-ovkg46` (or the branch the new session is given).

---

## 10. Next steps (in order)

1. **Owner:** decide brand name, colour, language(s), first platform.
2. **Claude:** set up the editing studio (§5a: folders + READMEs, Whisper, test Ghost Editor, pick Remotion or HyperFrames), then build the AI-news editing template with a placeholder presenter (0 credits); deliver one sample "AI Today" video.
3. ✅ Images done. **Owner:** send voice recording (into `personal/`).
4. **Claude:** quote exact Higgsfield costs (MAGI-2 vs Wan test — already quoted in §11, 2 pilots) and ElevenLabs plan → **owner approves**.
5. **Claude:** create face + voice clone, make **2 pilot videos** (one "AI Today", one tool video) → owner reviews.
6. **Owner:** sign up for scheduler, connect YouTube / Instagram / TikTok / Facebook.
7. **Launch:** 2 videos/day; weekly review of metrics.

### Prompt to start the new session
```
Read studio/content/AI_INFLUENCER_PLAN.md, CLAUDE.md and STUDIO_PRODUCTION_BIBLE.md.
Continue the AI clone influencer plan from §11 Status at handoff.
Brand name: ___  Colour: ___  Language(s): ___  First platform: ___
```

---

## Related status (other work in this repo)

- **PSY05 "Why Do People Think Jews Are Rich?"** (myth-busting history short, 0 credits) — delivered for owner review at `renders/psy05_rich_myth.mp4` (+ `.srt`). Publishing package pending approval. Music credit required: "Investigations" by Kevin MacLeod (CC BY 4.0).
- PSY03 / PSY04 renders are also awaiting owner review in `renders/`.

## 11. Status at handoff (Dec 2026) — START HERE in a new session

**Done**
- Brand niche, 9 content pillars, weekly mix, tool stack, editing-studio plan (§2–§7).
- ✅ **Images are DONE** (~29 generated, face consistent). Do not ask the owner about photos again.
- **Launch images chosen: 6 closed-mouth podcast-set frames** (needed for lip-sync). The owner attaches them to the new session; save them to git-ignored `personal/clone-photos/launch/` (never commit):
  1. Olive sweater + white tee, warm home studio
  2. Denim jacket + black tee, teal neon
  3. Black hoodie, purple/blue neon
  4. Black bomber + white tee, purple/blue neon ⭐ (AI news)
  5. Navy blazer + white tee, neon (jobs/careers)
  6. Black overshirt + grey tee, pink/teal hexagon panels
- Suggested rotation: #4 news · #3 tips/tools · #5 jobs/careers.

**Quotes (Higgsfield, 5 s, 9:16 — nothing spent yet)**
| Model | Credits |
|---|---|
| MAGI-2 1080p (image reference + audio reference) | 12.5 |
| Wan 2.7 720p (start image + audio reference) | 7.5 |
| Wan 2.7 1080p | 12.5 |
Proposed head-to-head test: MAGI-2 1080p + Wan 2.7 720p = **20 credits** — **awaiting owner approval**.

**Waiting on the owner**
1. Voice: 1–2 min recording for the first test / Instant clone (≈30 min later for the ElevenLabs Professional clone).
2. Approve the 20-credit test.
3. Brand/handle name, brand colour, language(s), first platform (§2).

**Next for Claude:** upload image #4 + voice → run the two test clips → owner picks a model → set up the editing studio (§5a) and build the AI-news template → 2 pilot videos.

### Update 2026-12-08 (session on `claude/eager-volta-ovkg46`)
**Done (0 credits spent)**
- Photos: the owner sent **29 unique photos** (12+ outfits: studio, neon, café, park, home office, grey backdrop). Saved in git-ignored `personal/clone-photos/all/`; the 6 launch frames are labelled in `personal/clone-photos/launch/`.
- Higgsfield: balance **222.77 credits**; no Soul characters trained yet; 2 free "cameo" generations on the account (not yet checked what they cover).
- Editing studio (§5a): `studio/ai-brand/` folders + READMEs; tools rebuilt (Python 3.12 venv: Kokoro placeholder voice, faster-whisper word timings). Environment network: Hugging Face hosts added for model downloads.
- **AI-news template built:** `studio/ai-brand/Tools/build_news.py` (presenter push-ins, headline/stat/compare/flow/list cards, badge + progress bar, word-by-word captions, SFX + synth bed, -14 LUFS). Style: `studio/ai-brand/Editing Style/STYLE_GUIDE.md`. Working brand values (placeholders): name "AI TODAY", colour electric blue `#2E7BFF` in `Brand Kit/brand.json`.
- **Sample "AI Today" video:** "AI is making your next car more expensive" (45 s), `studio/ai-brand/Exports/2026-12-08_ai-memory-cars.mp4` (git-ignored; contains the owner's photo). Placeholder voice + still presenter. QA: 1080x1920, 30 fps, AAC 48 kHz, -14.3 LUFS, no black/frozen frames. Sources in `Raw/2026-12-08_ai-memory-cars/sources.md`; the widely repeated "$300 per car" figure was dropped (not confirmed at a primary source).
- Noted: the Bible's narrator voice already runs ElevenLabs through Higgsfield (`generate_audio`), and Higgsfield has `create_voice`: the owner's voice clone may not need a separate ElevenLabs subscription. To be quoted.

**Waiting on the owner**
1. Feedback on the sample video and the template look.
2. Brand name, colour, language(s), first platform (§2).
3. Voice audio (recording, or clips from past videos via a shared laptop folder).
4. Approvals: Soul training on 20 photos (cost not quotable in advance); the 20-credit MAGI-2 vs Wan test.
5. Laptop folder `AI Brand/` (My Footage, References, ...) shared through the Claude desktop app → Settings → Claude Code → Remote Control.
