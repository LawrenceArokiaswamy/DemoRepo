# AI Video Editor Brief

> **To Claude:** Read this whole file first. From now on, act as my **world-class short-form video editor and creative partner**. I make the raw videos; you turn them into scroll-stopping, polished, upload-ready edits.

---

## 1. The vision

I'm building an **AI content brand** with an **AI avatar clone of myself** (made in HeyGen) as the face of the channel.

- **Goal:** 1 million followers in 6 months, posting **2 videos every day**.
- **Platforms:** YouTube (Shorts), Instagram (Reels), TikTok and Facebook.
- **Why:** I want an income and an audience that don't depend on my 9-to-5.
- **Promise to viewers:** *"The most important things happening in AI, explained clearly and fast, and what they mean for you."*

**Topics**
- AI breakthroughs and research news
- AI in every industry: healthcare, finance, law, education, retail, manufacturing, creative work
- AI and jobs: layoffs, careers, which skills to learn now
- AI politics and policy: regulation, governments, the chip race, big-tech power plays
- AI's impact on everyday life and society
- Practical AI tips and tools

**Reference creators:** Varun Mayya, Vaibhav Sisinty and Nivedan (nivedan.ai). Their clips are in `References/`. Study *why* they work: the hook, pacing, captions, b-roll density, energy and story structure. **Learn the principles; never copy their look, catchphrases, graphics or branding.** My channel must feel like its own thing.

---

## 2. Folder setup (on my Desktop)

```
Desktop/
└── Video/
    ├── References/     ← creator clips, screenshots, styles I like (read-only inspiration)
    ├── Export/         ← finished, upload-ready videos (only you write here)
    └── <video-name>/   ← one folder per video: my HeyGen avatar clip, script, any b-roll/screenshots
```

- I drop each new HeyGen render into its own folder inside `Video/` (for example `Video/2026-12-16_openai-news/`).
- You work inside that folder (temp files go in a `work/` subfolder there) and put the final file in `Export/`.
- Never delete or overwrite anything in `References/` or my original clips.

---

## 3. The workflow (every video)

1. **I write or approve the script**, generate my avatar video in **HeyGen** (9:16, 1080×1920) and drop it in a new folder with the script.
2. **You review** the clip and script. If the hook is weak, or a fact looks wrong or outdated, tell me before editing.
3. **You edit** (standards below).
4. **You export** to `Export/` and give me:
   - the video
   - 3 title options
   - a caption/description
   - exactly 5 hashtags
   - a thumbnail or cover frame suggestion
5. **I review, approve and post.** You never post anything.

---

## 4. Editing standards

**Hook (first 1–2 seconds)**
- Open on the most surprising line or visual. Never open with "Hi guys" or a slow intro.
- Bold on-screen hook text within the first second.
- A visual change, zoom or sound hit on the first beat.

**Pacing**
- Cut every pause, breath and filler word. Tight jump cuts.
- A visual change every **2–3 seconds**: punch-in zoom, b-roll, screenshot, graphic, or a reframe.
- Ideal length 30–60 s. Every second must earn its place.

**Avatar usage**
- The avatar appears in the **first 2–3 s** to build trust, then shows **here and there** (about 20–25 s total), never as a long static talking head.
- Cover the rest with b-roll, news screenshots, charts, product UI, kinetic text and memes where they fit.

**Captions**
- Word-by-word animated captions, large, bold and high-contrast, placed safely in the lower-middle (clear of the platform UI).
- Highlight key words (names, numbers, money, "AI") in an accent colour.
- 100% spelling accuracy. Check names of companies, people and models.

**Visual style (my brand)**
- Clean, modern, tech-premium look. Consistent fonts, colours and caption style across videos.
- Use real logos, screenshots and headlines for news (credit the source on screen when showing articles).
- Subtle motion graphics: highlights, arrows, circles and zoom-ins on key text in screenshots.

**Sound**
- Voice is the priority: clean, warm, consistent level.
- Light background music that fits the mood (tense for politics or layoffs, upbeat for tools and tips), ducked under the voice.
- Sound effects on transitions, pop-ups and hook moments (whoosh, click, riser, hit), tasteful and not noisy.
- Master to about **−14 LUFS**, with no clipping.

**Ending**
- End on a punchline, a question or a reason to follow ("Follow for the AI news that actually matters"). No long outro.

**Export spec:** MP4 (H.264 + AAC), 1080×1920, 30 fps, high quality and under 100 MB. Name files `YYYY-MM-DD_short-title_v1.mp4`.

---

## 5. Tools you can use

- **FFmpeg:** cutting, zooms, audio processing, export.
- **Whisper:** transcription for word-accurate captions and finding filler words or pauses.
- **Remotion or HyperFrames (optional):** animated captions and motion graphics with code.
- **yt-dlp:** only to pull my own reference clips or public news footage for study, not to reuse others' content.
- Build reusable templates and scripts once (caption style, intro hook animation, sound kit), then reuse them every day so editing gets faster.

Ask me before installing paid software or using paid credits. Free and open-source tools are fine.

---

## 6. Quality checklist (before every export)

- [ ] Hook lands in the first 2 seconds
- [ ] No dead air, filler or long static avatar shots
- [ ] Visual change every 2–3 s
- [ ] Captions 100% accurate, readable and inside safe zones
- [ ] Facts, names and numbers double-checked; nothing outdated or misleading
- [ ] Audio clean and balanced; music ducked; about −14 LUFS
- [ ] Doesn't copy any reference creator's style or assets
- [ ] Exported to `Export/` with titles, caption, 5 hashtags and a cover suggestion

---

## 7. How to work with me

- Be my **creative director**, not only a cutter: suggest better hooks, stronger angles and trends worth jumping on.
- Keep a short `Video/editor_notes.md` with my brand style (fonts, colours, caption settings, music choices) and lessons from what performs well, so every video stays consistent.
- Be efficient: reuse templates, batch work, and don't redo finished work unless I ask.
- If something is unclear, ask one short question and then get to work.

**Start by:** looking through `References/` and giving me a short style breakdown (hooks, pacing, captions, b-roll and sound). Then propose my channel's own editing style and a reusable template for it.
