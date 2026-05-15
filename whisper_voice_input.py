"""
Voice input for Claude Code using local Whisper.
Hotkey: Ctrl+Shift+R  — toggle recording on/off.
Transcribed text is copied to clipboard, ready to paste.
"""

import sys
import threading
import tempfile
import os
import time
import queue

import numpy as np
import sounddevice as sd
import whisper
import pyperclip
import keyboard

# ── Config ────────────────────────────────────────────────────────────────────
HOTKEY       = "ctrl+shift+r"
SAMPLE_RATE  = 16000          # Whisper expects 16 kHz
CHANNELS     = 1
MODEL_SIZE   = "base"         # tiny | base | small | medium | large
# ─────────────────────────────────────────────────────────────────────────────

recording    = False
audio_chunks = []
lock         = threading.Lock()


def load_model():
    print(f"Loading Whisper model '{MODEL_SIZE}' (first run downloads it) ...")
    model = whisper.load_model(MODEL_SIZE)
    print("Model ready. Press Ctrl+Shift+R to start/stop recording.\n")
    return model


def audio_callback(indata, frames, time_info, status):
    if status:
        print(f"[audio] {status}", file=sys.stderr)
    with lock:
        if recording:
            audio_chunks.append(indata.copy())


def transcribe(model):
    with lock:
        chunks = list(audio_chunks)

    if not chunks:
        print("[whisper] No audio captured.")
        return

    audio = np.concatenate(chunks, axis=0).flatten().astype(np.float32)

    # Whisper needs float32 PCM in [-1, 1] at 16 kHz — sounddevice gives that.
    print("[whisper] Transcribing ...")
    result = model.transcribe(audio, language=None, fp16=False)
    text   = result["text"].strip()

    if text:
        pyperclip.copy(text)
        print(f"[whisper] Copied to clipboard:\n  {text}\n")
    else:
        print("[whisper] Nothing recognised.\n")


def toggle(model):
    global recording

    with lock:
        recording = not recording

        if recording:
            audio_chunks.clear()
            print("[rec] Recording ... (press Ctrl+Shift+R to stop)")
        else:
            print("[rec] Stopped.")

    if not recording:
        # Run transcription on a background thread so the hotkey returns fast.
        threading.Thread(target=transcribe, args=(model,), daemon=True).start()


def main():
    model = load_model()

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32",
        callback=audio_callback,
    ):
        keyboard.add_hotkey(HOTKEY, toggle, args=(model,))
        print(f"Listening for hotkey [{HOTKEY.upper()}]  —  Ctrl+C to quit.\n")
        try:
            keyboard.wait()          # blocks until process is killed
        except KeyboardInterrupt:
            print("\nBye.")


if __name__ == "__main__":
    main()
