# Pixel Theater Animation

> Pixel-art characters acting in game-like sets; pure-code sprites, palettes and game UI fables.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Stickman and character styles). Version 1.2.0.

Directs and builds pixel-art story animations in pure code: thin-line pixel actors with small costume accessories act in game-like sets drawn on a low-resolution canvas (320x180 or 180x320) and scaled up with nearest-neighbour, using a fixed 16-colour palette, a bitmap pixel font, planted-foot walk cycles, game UI (choice boxes, HP hearts, cursors) as storytelling devices and a typewriter reflection ending. Use when the user asks for "pixel art video", "8-bit / 16-bit style", "retro game style story", "pixel theater", "RPG dialogue box animation", "life choices as a game", "choose A or B video" or game-inspired fables and dark comedy. Produces an event ledger, a deterministic Canvas2D scene for 16:9 and 9:16, caption plan and causal SFX spotting.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/pixel-art-theater-style.git ~/.claude/skills/pixel-art-theater-style
```

Project-only install: clone into `<your-project>/.claude/skills/pixel-art-theater-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `pixel-art-theater-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the pixel-art-theater-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  budget-quest.md
references/
  sprites-ui-sound.md
scripts/
  pixel_frame_check.py
templates/
  event-ledger.md
  scene.html
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
