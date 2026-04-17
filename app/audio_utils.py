import subprocess
import os

def normalize_audio(input_path: str) -> str:
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    filename = os.path.basename(input_path)
    name, ext = os.path.splitext(filename)
    output_dir = "outputs/normalized"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{name}_normalized.wav")
    
    cmd = [
        "ffmpeg", "-y", "-i", input_path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        output_path
    ]
    
    try:
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"FFmpeg normalization failed: {e.stderr.decode('utf-8')}")
        
    return output_path
