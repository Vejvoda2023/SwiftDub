import sys
from app.audio_utils import normalize_audio

if len(sys.argv) < 2:
    print("Missing input file")
    sys.exit(1)

input_file = sys.argv[1]
try:
    out = normalize_audio(input_file)
    print(f"Normalized audio saved to: {out}")
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
