import os
import sys

# Add project root to PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.kokoro_engine import synthesize_kokoro

text = "Built for garage repairs, weekend projects, and real metal work. Plasmargon gives DIY welders the control they need without overcomplicating the setup."
os.makedirs("outputs", exist_ok=True)
out_path = "outputs/kokoro_en_test.wav"
print(f"Generating test audio to {out_path}...")
try:
    res = synthesize_kokoro(text, lang_code="a", voice="af_heart", output_path=out_path)
    print(f"Success! Audio saved at {res}")
except Exception as e:
    print(f"Failed: {e}")
    sys.exit(1)
