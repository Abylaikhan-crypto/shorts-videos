# Paper & Plot — how to run the channel (read this first in every scheduled run)

Channel: YouTube Shorts "Paper & Plot", animated family-drama stories, English audience. Owner Abylaikhan writes Russian: reply in Russian, short.
He asked Claude to make, schedule and check everything itself (23 Dec 2026).

## Each run
1. Buffer org 6b098119e98ed22e377d5d9f, YouTube channel 6b0982208541f09ecbc16e0d. list_posts with metrics: check that EVERY part really went out.
   A post in `error` = reschedule it, and if later parts are waiting, shift them so parts never go out of order.
2. Compare views and like % by format, append a line to the table below, choose the next stories accordingly.
3. Restore /home/claude/short if missing: copy engine/ from this repo; `pip install --break-system-packages pycairo kokoro-onnx soundfile`;
   kokoro-v1.0.onnx + voices-v1.0.bin (github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0) into /home/claude/tts; `python3 synth_music.py`.
4. Make 6 videos: `<ep>/script.py` -> make_audio.py -> `<ep>_shots.py` (exec x_common.py) -> `dna.py <ep> mids` + sheet.py, LOOK at the sheet
   -> `dna.py <ep> cuts`, check cuts are increasing -> `dna.py <ep> render` -> `<ep>/cues.py` -> `mix2.py <ep> out.mp4` -> look at stills.
5. Push videos + engine to this repo, use commit-hash raw URLs (<100 MB). Buffer: 1 video a day, 19:00 Asia/Almaty, max 10 queued.
   Metadata: type short, categoryId 1, public, madeForKids false. Description ends "This story is fiction."
6. Send the videos with a 1–2 line Russian plot summary each, and the numbers.

## Rules
- Vector cartoon only. No AI-generated images, no Veo (he found it too expensive; those videos also got 9–41 views).
- Calm narrator with pauses, a separate voice per character, music + sound effects, hook text in the first 2 seconds.
- No thrillers or horror. Kind twist. No repeats of plots already in this repo.
- Other chats post Bux Academy to Instagram/TikTok in the same Buffer account: never touch those posts.

## Results (views)
| Batch | Length | Views |
|---|---|---|
| DNA 1-3 | 78-81 s | 1230 / 1040 / 1055 |
| Mom's Secret Job 1-3 | 54-56 s | 1024 / 1032 / 1125 |
| Lunchbox Notes 1-3 | 46-53 s | 1280 / 1014 / 1001 |
| Bleachers 1-3 | 31-40 s | 994 / 808 / 926 |
| Midnight Drive 1-3 | 29-38 s | 404 / (failed 18 Dec, re-sent 23 Dec) / 861 |
| Birthday Envelopes 1-3 | 28-38 s | 1140 / 923 / ? |
Shorter parts did not help (like rate also fell to 1-2% from 2-2.8%), so back to 45-60 s.
Test 24-29 Dec: Extra Plate (3 parts) against three complete one-video stories: Empty Bus Stop, My Teacher Failed Me, Mom's Old Coat.
