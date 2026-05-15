# CC Whisper Self-Stack

> Speak your prompt — paste it into Claude Code. No cloud, no subscription, no typing.

---

## What This Is

This project is a lightweight voice input tool that bridges your microphone and [Claude Code](https://claude.ai/code). It uses **OpenAI Whisper running locally** on your machine to transcribe speech to text, then copies the result to your clipboard so you can paste it directly into Claude Code's prompt input.

No audio is ever sent to a server. Everything runs offline after the one-time model download.

---

## Why I Built This

I use **Claude Code as my AI coding assistant** daily — for writing scripts, debugging, refactoring, and asking architectural questions. Typing long, detailed prompts can slow down the flow of thought. Speaking is faster and more natural, especially when describing a problem out loud.

This tool removes the friction. I press a hotkey, describe what I want, press the hotkey again, and my words appear in Claude Code ready to send. It feels like pair programming with voice.

The whole stack is **self-hosted and free**:
- [OpenAI Whisper](https://github.com/openai/whisper) — open-source speech recognition, runs locally
- [sounddevice](https://python-sounddevice.readthedocs.io/) — microphone capture
- [pyperclip](https://github.com/asweigart/pyperclip) — clipboard integration
- [keyboard](https://github.com/boppreh/keyboard) — global hotkey listener

---

## How It Works

```
[ Microphone ] ──► [ sounddevice ] ──► [ Whisper (local) ] ──► [ Clipboard ] ──► [ Claude Code ]
```

1. Press `Ctrl+Shift+R` — recording starts
2. Speak your prompt naturally
3. Press `Ctrl+Shift+R` again — Whisper transcribes
4. Text is on your clipboard — paste into Claude Code and send

---

## Requirements

- Python 3.9+
- [ffmpeg](https://ffmpeg.org/) on PATH

Install ffmpeg on Windows:
```powershell
winget install ffmpeg
```

---

## Installation

```powershell
git clone https://github.com/martsos/CC_wisper_selfstack.git
cd CC_wisper_selfstack
pip install -r requirements.txt
```

The first run downloads the Whisper model (~74 MB for `base`) to `~/.cache/whisper`. After that it is fully offline.

---

## Usage

```powershell
python whisper_voice_input.py
```

Or double-click `run.bat`.

| Hotkey | Action |
|--------|--------|
| `Ctrl+Shift+R` | Start recording |
| `Ctrl+Shift+R` | Stop → transcribe → copy to clipboard |

Then switch to Claude Code and paste (`Ctrl+V`).

---

## Configuration

All options are at the top of `whisper_voice_input.py`:

| Variable | Default | Description |
|----------|---------|-------------|
| `HOTKEY` | `ctrl+shift+r` | Global hotkey to toggle recording |
| `MODEL_SIZE` | `base` | Whisper model: `tiny` / `base` / `small` / `medium` / `large` |
| `SAMPLE_RATE` | `16000` | Audio sample rate (Whisper expects 16 kHz) |

**Model size trade-off:**

| Model | Size | Speed | Accuracy |
|-------|------|-------|----------|
| tiny | 39 MB | fastest | basic |
| base | 74 MB | fast | good |
| small | 244 MB | medium | better |
| medium | 769 MB | slow | great |
| large | 1.5 GB | slowest | best |

For everyday Claude Code prompts, `base` is the sweet spot.

---

## My Workflow with Claude Code

1. Open Claude Code in terminal or IDE
2. Run `whisper_voice_input.py` in the background
3. Think about what I want to ask or build
4. Press `Ctrl+Shift+R`, speak, press again
5. Paste into Claude Code, hit Enter
6. Claude Code assists — I review, refine, repeat

This loop makes it easy to describe complex ideas, explain bugs out loud, or dictate longer instructions without losing the thought while typing.

---

## License

MIT — do whatever you want with it.
