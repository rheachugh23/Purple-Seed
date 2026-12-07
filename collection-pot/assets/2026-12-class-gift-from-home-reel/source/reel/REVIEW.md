# Review: class-gift Christmas Reel (v1 render)

Export: `../../export/class-gift-reel_1080x1920.mp4` · 1080×1920 · 30 fps · 28.5 s · Instagram Reels

## Creative calls

- **Opening as the client's split-screen template:** same place, same camera, two times of day (8:45AM/8:45PM, 11AM/5PM). The third pair turns the template into the switch: LAST CHRISTMAS / THIS CHRISTMAS.
- **The new way emerges from the old way.** The THIS CHRISTMAS half grows out of its split panel to fill the frame with no cut. The picture is offset so the panel's crop carries straight on.
- **Match cut:** the rep's hands holding the phone cut to Chip holding his phone (the emailer hero).
- **The Pot is the graphic system throughout:**
  - giant Pot crops on every brand frame (guidelines p.42–44)
  - Pot-shaped reveals into Step 1, Step 4 and the end card
  - Pot step numbers, and Pot full stops on key lines
  - festive Pot baubles in secondary colours (only on white or pink, never on gold)
  - Pot-shaped snow
- **No faces anywhere.** Every live-action clip was checked frame by frame. On the high street, background shoppers are blurred and seen from behind.
- **Sound:**
  - Music is an ElevenLabs instrumental at 115 bpm. A volume envelope and a low-pass keep the old way muffled and quieter; it dips for LAST/THIS CHRISTMAS and opens fully at 7 s, when the new way fills the frame.
  - Effects sit on visible actions only: coins, phone buzz, street, pops on Pots, tiles, labels and the button, paper fold, whooshes on cuts and reveals, and one riser into the end card.

## Measured vs looked at

- **Measured:**
  - `hyperframes check --safe-zone reels` passes with no errors and no warnings.
  - The music bed: −17.4 LUFS, −0.9 dBTP, no clipping, 115 bpm.
  - Effect peaks, used to time each hit.
  - The rendered file's loudness (see Sound check below).
- **Looked at:**
  - every beat frame, every cut strip, and the phone-width sheet
  - each Higgs clip as a frame sheet, plus full-resolution crops of top edges and backgrounds for faces
- **Not checked by ear:** the sound was measured, not heard. A person should listen once, mainly to the balance of music against the pops, before posting.

## Weakest shot

- **Step 2 ("Split it for the teacher and TA"):** the cleanest frame, but the plainest action. Two Pots slide apart. With more time it could show the money visibly dividing, such as small coins or hearts flowing into each Pot.
- **High-street clips:** these are AI-generated. The walker's gait is convincing at Reels size but would not hold up on a big screen.

## Warnings kept

- None in the final check. An earlier `line_unread` on the end card was a measurement artefact of the Pot mask. It was resolved by bringing the end-card text in as the reveal completes. On frames, the closing lines hold for about 2.9 s.

## Sound check (rendered file)

- **As rendered:**
  - −17.7 LUFS integrated, −1.0 dBTP, no clipping.
  - The strongest hits land on screen actions: 1.0–2.0 s (coins, phone), 23.5 s (card), 25.1 s (riser and reveal into the end card).
- **Delivered:**
  - Two-pass `loudnorm` to the social range, video stream copied untouched.
  - Result: −14.7 LUFS integrated, −1.2 dBTP, no clipping. The film's own dynamics (quiet old way, open new way) are preserved.
- **Possible improvement:** the music's final chord rings out by about 27 s, so the last 1.5 s under CREATE A POT are near-silent. That reads as a clean ending and loops well. If a fuller finish is wanted, start the bed 0.5 s later or add a short reverb tail.
