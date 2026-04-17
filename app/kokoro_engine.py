from kokoro import KPipeline
import soundfile as sf
import os
import torch
import numpy as np

def synthesize_kokoro(
    text: str,
    lang_code: str = "a",
    voice: str = "af_heart",
    output_path: str = "outputs/kokoro_out.wav",
) -> str:
    try:
        pipeline = KPipeline(lang_code=lang_code)
        generator = pipeline(
            text, voice=voice, speed=1, split_pattern=r'\n+'
        )
        audio_chunks = []
        for i, (gs, ps, audio) in enumerate(generator):
            if audio is not None:
                if isinstance(audio, torch.Tensor):
                    audio_chunks.append(audio.numpy())
                else:
                    audio_chunks.append(audio)
        if not audio_chunks:
            raise ValueError("No audio generated.")
            
        final_audio = np.concatenate(audio_chunks)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        sf.write(output_path, final_audio, 24000)
        return output_path
    except Exception as e:
        raise RuntimeError(f"Kokoro synthesis failed: {str(e)}")
