import os

def cosyvoice_available() -> bool:
    return os.path.exists("vendor/CosyVoice/webui.py")

def synthesize_cosyvoice(
    text: str,
    prompt_text: str,
    prompt_wav_path: str,
    output_path: str
) -> str:
    if not cosyvoice_available():
        raise RuntimeError("CosyVoice not embedded. Please start independent service at http://localhost:50000")
    
    raise NotImplementedError("CosyVoice integrated UI is experimental. Please use independent service.")
