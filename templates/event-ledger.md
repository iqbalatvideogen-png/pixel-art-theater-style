# Event ledger: <project title>

Ratio(s): <16:9 / 9:16>  ·  Logical canvas: <320x180 / 180x320>  ·  Palette variation: <Daylight Road>

One row per event. Times in seconds on the final timeline. Picture, captions and SFX all read from this table.

| id | beat | spoken cue (time) | actor / object | anticipation | contact / trigger | response (object) | reaction (actor) | settled state | SFX (time) or reason for none |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E01 | B01 | "one parcel left" (0.3) | courier | - | walk starts 0.0 | - | - | at signpost 4.4 | steps every 0.28 s |
| E02 | B02 | (silent) | choice box | look up 4.5-4.9 | box opens 4.9 | question types 5.25-5.85 | point at sign 6.0-6.4 | B selected 7.6 | ui-open 4.9, blip 6.0/6.9, confirm 7.6 |
| E03 | B03 | "other plans" (8.8) | foot / mud | step 9.6-10.2 | foot sinks 10.2 | splash 10.2-10.8, heart lost 10.35 | recoil 10.22-10.5 | foot pulled out 11.6 | squelch 10.2, damage 10.35, pop 11.6 |
| E04 | END | after last line | reflection | - | first glyph 13.4 | typing 13.4-15.4 | parcel lift 14.6-15.2 | pulse hold 15.4-16 | tick per glyph |

## Principal action by shot

| shot | start | end | principal actions (ids) | longest gap (s) | quiet-hold reason |
| --- | --- | --- | --- | --- | --- |
| A | 0.0 | 8.6 | E01, E02 | 0.4 | - |

## Caption plan

| start | end | text | width (logical px, incl. shadow) | limit |
| --- | --- | --- | --- | --- |
| 0.3 | 4.5 | ONE PARCEL LEFT. ONE HOUR OF LIGHT. | 187 | 292 |

## Checks

- [ ] No consequence before its trigger
- [ ] Every contact has an SFX or a stated reason
- [ ] Every gap <= 2.5 s or has a stated reason
