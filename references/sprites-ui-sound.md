# Pixel theater: sprites, UI and sound in depth

## Walk cycle maths (as implemented in the template)

- Root moves at constant speed `v = distance / duration`. Cycle length `c` (0.5-0.6 s). Root travel per cycle `S = v * c`.
- Each leg: phase `p` in [0,1), leg B offset by 0.5. Stance (`p < 0.5`): foot offset relative to root goes from `+S/4` to `-S/4`, which keeps the foot fixed in world space. Swing: offset goes `-S/4 -> +S/4` with lift `2.2 * sin(pi * s)`.
- Knee from two-bone IK with fixed thigh/shin; bend toward the facing direction. Arms swing opposite to legs, amplitude 0.45 rad.
- Footstep SFX times: `t0 + k * c / 2` for each half-cycle; generate them from the same parameters the picture uses.

## Poses worth keeping in a library

| Pose | Key settings |
| --- | --- |
| Look up at a sign | lean -0.08, head offset +1 px forward |
| Point | near upper arm 2.3 rad from down, forearm -0.2 |
| Recoil | lean -0.22 over 0.28 s, then settle 0.4 s |
| Wipe forehead | near arm to 2.7 / -1.9, hold 0.4 s, sweat pixel falls 6 px |
| Sit on a rock | hip on the rock top, feet planted 9-11 px forward |
| Press button | anticipation lift 2 px, press 1 px down on contact frame, button cap depresses on the same frame |

## UI components

- **Choice box:** dark navy fill, 1 px cream border inset 2 px, question top-left, options indented 10 px, cursor triangle 4 px. Selected option teal; unselected haze.
- **HP hearts:** 7x6 pixel hearts, brick red when full, slate when empty; label "HP" in cream. Loss blinks at 5 Hz for 0.8 s.
- **Progress / time:** bars in 1 px steps; large day counters use scale-2 bitmap digits.
- **Cursor (mouse):** an 11x16 arrow drawn from a bitmap; clicks show a 1 px ring expanding 3 frames.
- **Dialogue box:** same as choice box; speaker name in teal; typewriter at 16-20 glyphs/s; skip ticks on spaces.

## Caption measurement

Use `textWidth(s)` in logical pixels; include the 1 px shadow. 16:9 single line max 292 px. 9:16 target 108 px (60 percent of 180), hard max 117 px (65 percent). If a phrase does not fit, split at a meaning boundary and give each part at least 1.2 s.

## Sound palette

| Event | Suggested sound | Level |
| --- | --- | --- |
| Footstep dirt | soft tap, alternate two samples | -20 dB |
| UI open/close | short square-wave sweep up/down | -14 dB |
| Cursor move | 30 ms blip | -16 dB |
| Confirm | two-note chime | -12 dB |
| Damage / heart loss | three-note down arpeggio | -12 dB |
| Typewriter tick | softened mechanical key, randomised pitch +/-3 percent from a seed | -22 dB |

Generate chiptune effects procedurally (e.g. with Python + numpy square waves) or use cleared libraries; record source and licence in `review/credits.md`.

## Music direction

Write a music brief per story: tone, tempo, turning points, where it drops. Pixel visuals do not require 8-bit music; a soft piano or lo-fi bed often fits reflective fables better. Duck 9 dB under narration; lift 3 dB after the last line for the reflection.
