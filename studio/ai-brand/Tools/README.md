# Tools

## build_news.py: AI-news Short builder (0 credits)
```
HF_HUB_DISABLE_XET=1 /home/user/tools/brand-venv/bin/python "studio/ai-brand/Tools/build_news.py" studio/ai-brand/Raw/<slug> [--preview]
```
Input: `Raw/<slug>/script.json` (beats: `say` + `shot`) and `Brand Kit/brand.json`. Output: `Exports/<slug>.mp4` + `.srt` (git-ignored).
`--preview` renders 540x960 in ~35 s; the full 1080x1920 render takes ~1 min for 45 s of video.

Shot types: `presenter` (`frame`: wide / punch), `headline` (kicker, headline), `stat` (value number or text, prefix, suffix, label, source),
`compare` (before/after + labels, label, source), `flow` (from, to, note), `list` (title, items).
Write numbers as digits in `say` ("70%", "$100", "2027"): the voice reads them and the captions show digits.

Placeholders, swapped later without touching the template:
- voice: Kokoro `am_michael` → the owner's cloned voice
- presenter: still photo with push-ins → Higgsfield clone clips for hook + close
- music: a synthesised pad → a licensed track

## Rebuilding the tools in a new session (a few minutes)
```
uv venv -p 3.12 /home/user/tools/brand-venv
VIRTUAL_ENV=/home/user/tools/brand-venv uv pip install faster-whisper kokoro soundfile pillow numpy "av>=14,<16"
```
Python 3.13 fails (spacy build), so use 3.12. Model weights come from Hugging Face: the environment allows huggingface.co,
us.aws.cdn.hf.co and cas-server.xethub.hf.co (added 2026-12-08); set `HF_HUB_DISABLE_XET=1`.
Audio mixing reuses `studio/engine/tools/mix.sh` (-14 LUFS, limiter).
