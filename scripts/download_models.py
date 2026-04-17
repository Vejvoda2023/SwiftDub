import os
from huggingface_hub import snapshot_download

def download_cosyvoice_models():
    models_dir = "models/cosyvoice"
    os.makedirs(models_dir, exist_ok=True)

    models_to_download = [
        "FunAudioLLM/CosyVoice2-0.5B",
        "FunAudioLLM/CosyVoice-300M",
    ]

    for model_id in models_to_download:
        print(f"Downloading {model_id} to {models_dir}...")
        try:
            snapshot_download(
                repo_id=model_id,
                local_dir=os.path.join(models_dir, model_id.split('/')[-1]),
                resume_download=True
            )
            print(f"Successfully downloaded {model_id}")
        except Exception as e:
            print(f"Failed to download {model_id}: {e}")

if __name__ == "__main__":
    print("Kokoro models are downloaded automatically by the package.")
    print("Starting CosyVoice models download...")
    download_cosyvoice_models()
    print("Download script completed.")
