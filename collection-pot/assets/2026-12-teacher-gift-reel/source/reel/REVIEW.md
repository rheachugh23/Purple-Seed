# REVIEW: Teacher gift reel, v2 (1 Dec 2026)

## v2 changes (client feedback)
- Cut the mug scene (s3) and its VO: the mug comes from everyone sorting their own gift, so it didn't follow from a class rep collecting money. s2 now ends with the gold Pot roll straight into "Sort your class gift from home". Film is 26.5 s.
- Teacher never gendered: "Pick a Gift Card they'll actually love", "Thoughtful for them." (re-recorded with Florence, fix take 1, gain-matched to take 2 at 0.92 and 1.19), chat "Who's sorting the teacher's Christmas present?", bubble "Thank you for everything!".
- Music starts 3.5 s into the bed so its build lands on the turn at 9 s; the mug-beat dip is gone. End frame holds 0.5 s longer so CREATE A POT reads.


## Creative calls
- Territory 2 (poor gift giving), told through the reluctant class rep; no faces. Storyline chosen by the client in script rounds v1–v3.
- The old way plays on White; a gold Pot rolls over it and the new way plays on Gold, matching the emailer hero (sofa Chip on gold).
- Every transition is a Pot: window carry (s1→s2→s3), gold Pot roll (s3→s4), white Pot growth (s5a→s5b), gold Pot rise and flood (s6→s7). Transitions sit at the end of the outgoing scene so nothing disappears before the wipe.
- Higgs clips (Seedance 2.5, 1080p, from the approved stills) on the three shots where motion matters: kitchen table (phone lights up), the gift dropping and opening to a mug, the clear desk push-in. The three chores shots stay stills with a push, cut on the VO.
- Logo: the stacked logo (guideline p.19; the brand has only stacked and linear), vector paths extracted from the guideline PDF, Black on Gold. Standard animation per p.24: a solid Pot bounces and flips once, lands and becomes the 'O'; P and T reveal from behind it, then COLLECTION rises from behind POT.
- VO: Florence take 2, cut at its own silences and placed on the beats.

## Measured vs looked at
- `check --safe-zone reels`: 0 errors, 0 warnings (lint, runtime, layout, motion, contrast, craft).
- Looked at: review beat sheet, all seven seam strips, then the three fixed seams again.
- Sound was measured (levels of the music bed), not heard. Music is ducked to 0.3 under VO, dips to 0.04 from 10.85–12.45 s for the mug beat, returns at 0.36 and lifts to 0.6 for the ending.

## Render and master
- `hyperframes render --quality delivery`: 1080x1920, 30 fps, 29.5 s, H.264 + AAC. One non-blocking 404 in the render log; frames sampled from the MP4 at 10 points show every font, image, clip and the logo correctly.
- Raw mix measured -20.8 LUFS, true peak -2.4 dBFS. Mastered after render with ffmpeg two-pass `loudnorm` (I=-14, TP=-1, LRA=9, video stream copied): -14.0 LUFS, peak -0.8 dBFS. Repeat this step after any re-render.

## Weakest shots
- s3 0:09–0:11: the bottom half is empty while the gift drops; the clip carries the motion, but a small "And after all that…" line could fill it.
- s5a: the phone is a still render; a live Pot-total counter on the screen would make "Everyone chips in" land harder.
- The two emailer Chip images are ~1000 px screenshots upscaled 2x (Lanczos, no AI); slightly soft at full size.

## Open
- SFX are the bundled Pixabay set (pop, whoosh, click, sparkle, chime). Six Epidemic Sound effects (phone buzz, coins, shop bell, mug on wood, sleigh bells, pen scribble) were licensed through Higgs, and pdn.epidemicsound.com is now allowed, but fetching them was blocked by this session's permission check. Swap them in once allowed.
