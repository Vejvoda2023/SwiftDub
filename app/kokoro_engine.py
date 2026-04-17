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
    # 自动检测设备，如果 CUDA 初始化有问题则回退到 CPU
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    
    try:
        # 初始化时显式指定设备
        pipeline = KPipeline(lang_code=lang_code, device=device)
        
        generator = pipeline(
            text, voice=voice, speed=1, split_pattern=r'\n+'
        )
        
        audio_chunks = []
        for i, (gs, ps, audio) in enumerate(generator):
            if audio is not None:
                if isinstance(audio, torch.Tensor):
                    audio_chunks.append(audio.cpu().numpy()) # 确保移到 CPU 再转 numpy
                else:
                    audio_chunks.append(audio)
                    
        if not audio_chunks:
            raise ValueError("No audio generated.")
            
        final_audio = np.concatenate(audio_chunks)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        sf.write(output_path, final_audio, 24000)
        return output_path
        
    except Exception as e:
        # 如果 CUDA 失败，尝试强制用 CPU 重试一次
        if device == 'cuda':
            print(f"CUDA initialization failed, retrying on CPU... Error: {e}")
            try:
                pipeline = KPipeline(lang_code=lang_code, device='cpu')
                generator = pipeline(text, voice=voice, speed=1, split_pattern=r'\n+')
                audio_chunks = [audio.numpy() if isinstance(audio, torch.Tensor) else audio 
                               for _, _, audio in generator if audio is not None]
                if audio_chunks:
                    final_audio = np.concatenate(audio_chunks)
                    sf.write(output_path, final_audio, 24000)
                    return output_path
            except Exception as e_cpu:
                raise RuntimeError(f"Both CUDA and CPU synthesis failed. CPU Error: {e_cpu}")
        
        raise RuntimeError(f"Kokoro synthesis failed: {str(e)}")
