# Harsh-critic review — v1.19.0 word-page YouTube embeds (2026-12-27)

Scope: app.js (renderWord video card + word-videos.json loader), styles.css
(.video-embed), word-videos.json (v1.0.0, 31 videos, 214 words),
tools/e2e_video_check.mjs (new), tools/build_word_videos.py (preserved).
data.json is NOT touched by this change (P2 audit runs in parallel).

## Checks run
- node --check app.js: OK.
- tools/e2e_video_check.mjs (headless Chromium, mobile 390px): 16 checks ALL PASSED
  (short 9:16, long 16:9, vertical long 9:16, unmapped word shows no card/no iframe,
  YouTubeで開く link, no JS errors).
- tools/e2e_check.mjs (full suite): 407 checks ALL PASSED.
- oEmbed on all 31 mapped video IDs: 29 public + embeddable; 2 scheduled-not-yet-public
  (photo- long V_90QcQqza0 → 12/30 19:00, mental Short gKvyagQgyTM → 1/15 19:00)
  return 403 as expected — their embeds self-heal at publish time.
- word-videos.json validation: 214 words, all exist in data.json; all 31 IDs are
  valid 11-char YouTube IDs; order per word is Short → prefix long → compilation long.
- ffprobe aspect ratios: compilation longs 4本 are 1080×1920 (vertical);
  prefix master longs 5本 are 1920×1080 (horizontal). Shorts are 9:16 by definition.
- tools/build_word_videos.py re-run reproduces word-videos.json byte-identically
  (including the vertical flags).

## Issues found during review (all fixed)
1. **Grade-label text in video titles (BLOCKER, caught by full E2E).**
   The first version rendered each video's title above its embed. Titles contain
   「英検3級」「英検準2級プラス」 etc., which tripped the standing rule
   "no grade-label text in the UI" (2026-12-23) on 5 word pages.
   Fix: titles are NOT rendered in the app (kept in word-videos.json as metadata only).
   The YouTube player shows its own title. iframe title attribute is just "〈単語〉の動画".
2. **Compilation longs assumed 16:9 (would have pillarboxed).**
   The 4 compilation longs are vertical 1080×1920, not horizontal. A 16:9 frame
   would have shown them small with black side bars.
   Fix: word-videos.json entries for the 4 carry `"vertical": true`; the app renders
   them in the 9:16 frame like Shorts. Build script patched to reproduce the flag.
3. **Tracking cookies from youtube.com embeds.**
   Fix: embeds use www.youtube-nocookie.com (no cookies until play).
   The "YouTubeで開く" link still goes to youtube.com.

## Accepted risks / open items (not blocking)
- **Scheduled videos show "unavailable" until publish.** photo- long (12/30 19:00)
  and mental Short (1/15 19:00) are mapped with confirmed URLs but not public yet;
  their word pages show an unplayable embed until the slot time. Self-heals, no action.
- **Badge vs mapping gap.** 561 distinct words carry the video=true badge but only
  214 are mapped, so 347 words show 「動画で紹介」 with no video card (their videos
  are not yet public/confirmed, e.g. batch-1 #5–#8/#10). The badge means "in a video",
  the card means "mapped + public". Coverage grows as new videos are confirmed;
  re-run tools/build_word_videos.py and extend its VIDEOS list.
- **spect- long word count.** The mapping uses the 24-word list (words/spect.json,
  13:44 matches the v2 file length); 4 of its words (inspector, prospective,
  respectable, unexpected) are not in data.json and are unmapped. An older record
  says the 24-word version was audit "要目視・未GO" — the record conflicts with the
  shipped v2 length. Not an app defect; verify the shipped spect- v2 content separately
  if it matters.
- **Mapping staleness.** word-videos.json is a manual snapshot. New public videos
  (12/28 6/day Shorts onward) need the VIDEOS list extended + rebuild. The script
  is preserved at tools/build_word_videos.py for that.

## Verdict
ACCEPT. Ship v1.19.0 (app code + word-videos.json). data.json untouched.
