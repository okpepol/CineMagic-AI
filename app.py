"""Optional Gradio interface for CineMagic AI.

Recommended free-first usage: run CineMagic_AI_Colab.ipynb in Google Colab.
This local app requires a compatible GPU/runtime and may not run on a typical laptop.
"""
import torch
import gradio as gr
from diffusers import CogVideoXPipeline
from diffusers.utils import export_to_video

MODEL_ID = "THUDM/CogVideoX-2b"
pipe = None

def load_model():
    global pipe
    if pipe is None:
        dtype = torch.float16 if torch.cuda.is_available() else torch.float32
        pipe = CogVideoXPipeline.from_pretrained(MODEL_ID, torch_dtype=dtype)
        if torch.cuda.is_available():
            pipe.enable_model_cpu_offload()
            pipe.vae.enable_slicing()
            pipe.vae.enable_tiling()
        else:
            raise gr.Error("A compatible GPU is required. Use the Colab notebook and select GPU if available.")
    return pipe

def generate(prompt, steps, guidance):
    if not prompt.strip():
        raise gr.Error("Please enter a scene description.")
    model = load_model()
    result = model(
        prompt=prompt.strip(),
        num_frames=49,
        num_inference_steps=int(steps),
        guidance_scale=float(guidance),
    )
    output = "cinemagic_generated_video.mp4"
    export_to_video(result.frames[0], output, fps=8)
    return output

with gr.Blocks(title="CineMagic AI", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🎬 CineMagic AI\n### Turn Your Imagination Into Movies\nDescribe a scene and generate a short video with CogVideoX-2B.")
    prompt = gr.Textbox(
        label="Scene description / وصف المشهد",
        lines=4,
        placeholder="A cinematic scene of a sailing boat crossing a golden sea at sunset..."
    )
    with gr.Row():
        steps = gr.Slider(10, 50, value=25, step=1, label="Generation steps")
        guidance = gr.Slider(1, 10, value=6, step=0.5, label="Prompt guidance")
    btn = gr.Button("✨ Generate video", variant="primary")
    video = gr.Video(label="Your generated video")
    btn.click(generate, inputs=[prompt, steps, guidance], outputs=video)
    gr.Markdown("Free GPU availability is not guaranteed. The Colab notebook is the recommended starting point.")

demo.launch()
