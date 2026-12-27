# Speech-style editor for Omar's talking videos (27 Dec 2026)
Free and offline: no ElevenLabs credits. Example: jobs/edit/plan048.py -> video/EDIT_TEST_dialysis_speech_style.mp4

0. Setup in a new session: `bash tools/edit/setup.sh` (models go in /home/claude/edit/models; the Whisper turbo reader is separate, see step 1).
1. Read the speech (sherpa_onnx Whisper turbo, model in /home/claude/asr/turbo, from the k2-fsa/sherpa-onnx "asr-models" releases). Correct the words by hand against what is heard. Lebanese stays Lebanese.
2. `align.py video.mp4 "corrected text" words.json start end` gives start and end of each word (38 s at most per run; do longer videos in parts).
3. `cutout.py video.mp4 dir top bottom a-b ...` cuts him out (about 1 s a frame, only for scenes that show him), then `headclip.py video.mp4 dir top` cleans the head outline.
4. Write the plan (copy plan048.py): scenes with a = start, b = end, bg = paper / dark / gold, media = disc, ring, cut, frame, full, panel; lines of words; strike; keep = parts of the source kept (pauses removed); hits; chords.
5. `render.py plan.json out.mp4 1.2,3.4` makes stills to check. Without times it makes the full video with whooshes, soft pad and -14 LUFS sound.

Rules: hook in the first 2 s, one idea per scene, scene change every 2-3 s, big word = the word he stresses, words never over his face, text between y 250 and 1430, handle always on. B-roll = his real photos first (refs/real, photos), then our clay scenes (then the AI label is needed). A picture twice at most. Check every scene on stills, then read the speech in the finished file again.
