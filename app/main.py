import gradio as gr
import os
from .kokoro_engine import synthesize_kokoro
from .cosyvoice_engine import cosyvoice_available, synthesize_cosyvoice
from .audio_utils import normalize_audio

def ui_kokoro(text, lang, voice, prefix):
    if not text.strip():
        return None, "Error: Text is empty"
    os.makedirs("outputs", exist_ok=True)
    out_path = f"outputs/{prefix}.wav"
    try:
        res_path = synthesize_kokoro(text, lang_code=lang, voice=voice, output_path=out_path)
        return res_path, f"Saved to {res_path}"
    except Exception as e:
        return None, f"Error: {str(e)}"

def ui_cosyvoice(text, ref_audio, prompt_text):
    if not cosyvoice_available():
        return None, "CosyVoice not found in vendor/. Please start independent service at http://localhost:50000"
    return None, "CosyVoice integration in UI is limited. Please use independent service at http://localhost:50000"

def ui_normalize(audio_file):
    if not audio_file:
        return None, "No file provided"
    try:
        out_path = normalize_audio(audio_file)
        return out_path, f"Saved to {out_path}"
    except Exception as e:
        return None, f"Error: {str(e)}"

with gr.Blocks(title="Local TTS Voiceover Lab") as demo:
    gr.Markdown("# Local TTS Voiceover Lab")
    
    with gr.Tab("Kokoro Quick Draft"):
        with gr.Row():
            with gr.Column():
                k_text = gr.Textbox(label="Input Text", lines=5, value="Built for garage repairs, weekend projects, and real metal work. Plasmargon gives DIY welders the control they need without overcomplicating the setup.")
                k_lang = gr.Dropdown(choices=["a", "b", "j", "z"], value="a", label="Language Code (a=American English, z=Mandarin Chinese)")
                k_voice = gr.Textbox(label="Voice", value="af_heart")
                k_prefix = gr.Textbox(label="Output Prefix", value="kokoro_test")
                k_btn = gr.Button("Generate with Kokoro")
            with gr.Column():
                k_audio = gr.Audio(label="Output Audio", type="filepath")
                k_msg = gr.Textbox(label="Status/Path", interactive=False)
        k_btn.click(ui_kokoro, inputs=[k_text, k_lang, k_voice, k_prefix], outputs=[k_audio, k_msg])
        
    with gr.Tab("CosyVoice Production"):
        gr.Markdown("### CosyVoice is recommended to run as an independent service.")
        gr.Markdown("**Access it at [http://localhost:50000](http://localhost:50000) once started.**")
        with gr.Row():
            with gr.Column():
                c_text = gr.Textbox(label="Input Text", lines=3)
                c_prompt = gr.Textbox(label="Prompt Text (for reference audio)")
                c_ref = gr.Audio(label="Reference Audio", type="filepath")
                c_btn = gr.Button("Check CosyVoice Status")
            with gr.Column():
                c_audio = gr.Audio(label="Output Audio", type="filepath")
                c_msg = gr.Textbox(label="Status/Message", interactive=False)
        c_btn.click(ui_cosyvoice, inputs=[c_text, c_ref, c_prompt], outputs=[c_audio, c_msg])
        
    with gr.Tab("Audio Normalize"):
        with gr.Row():
            with gr.Column():
                n_input = gr.Audio(label="Input Audio", type="filepath")
                n_btn = gr.Button("Normalize Audio (Loudness -16 LUFS)")
            with gr.Column():
                n_audio = gr.Audio(label="Normalized Audio", type="filepath")
                n_msg = gr.Textbox(label="Status/Path", interactive=False)
        n_btn.click(ui_normalize, inputs=[n_input], outputs=[n_audio, n_msg])

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
