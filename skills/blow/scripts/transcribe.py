"""Transcribe a candidate-supplied recording locally. Writes UTF-8 text to stdout."""
import argparse
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path)
    parser.add_argument("--model", default="small", help="Installed faster-whisper model name or path")
    parser.add_argument("--language", help="Spoken language code, e.g. ru. Default: detect.")
    parser.add_argument("--offline", action="store_true", help="Use a cached model without downloading")
    args = parser.parse_args()
    if not args.audio.is_file():
        parser.error("Recording file not found")
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        parser.exit(2, "Run this script with a Python environment containing faster-whisper.\n")
    model = WhisperModel(args.model, device="cpu", compute_type="int8", local_files_only=args.offline)
    segments, _ = model.transcribe(str(args.audio), language=args.language, vad_filter=True)
    found_speech = False
    for segment in segments:
        words = segment.text.strip()
        if words:
            print(words, flush=True)
            found_speech = True
    if not found_speech:
        print("No speech detected.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
