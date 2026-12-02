import tempfile
import time

# Import spaces before libraries that may touch CUDA.
import spaces
import gradio as gr
import torch
from diffusers import CogVideoXPipeline
from diffusers.utils import export_to_video

MODEL_ID = "THUDM/CogVideoX-2b"
NEGATIVE_PROMPT = (
    "violence, horror, scary, blood, weapons, adult themes, text, watermark, "
    "distorted faces, extra limbs"
)

# ZeroGPU captures this module-scope CUDA placement and loads weights on demand.
pipe = CogVideoXPipeline.from_pretrained(
    MODEL_ID, torch_dtype=torch.float16
).to("cuda")
pipe.vae.enable_slicing()
pipe.vae.enable_tiling()


@spaces.GPU(duration=90)
def generate_video(prompt: str, steps: int):
    if not prompt or not prompt.strip():
        raise gr.Error("اكتب وصف الفيديو أولاً.")

    started = time.perf_counter()
    result = pipe(
        prompt=prompt.strip(),
        negative_prompt=NEGATIVE_PROMPT,
        num_frames=49,
        height=480,
        width=720,
        guidance_scale=6,
        num_inference_steps=int(steps),
    )

    with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as f:
        output_path = f.name
    export_to_video(result.frames[0], output_path, fps=8)
    print(f"generation_seconds={time.perf_counter() - started:.1f}")
    return output_path


with gr.Blocks(title="CineMagic AI Kids — ZeroGPU") as demo:
    gr.Markdown(
        "# 🎬 CineMagic AI Kids\n"
        "اختبر توليد فيديو قصير من قصة أطفال باستخدام CogVideoX-2B. "
        "التشغيل يعتمد على توافر ZeroGPU والحصة المجانية."
    )
    prompt = gr.Textbox(
        label="وصف المشهد",
        lines=4,
        placeholder="A friendly rabbit and a lion cub explore a sunny forest...",
    )
    steps = gr.Slider(10, 12, value=12, step=1, label="خطوات التوليد")
    btn = gr.Button("إنشاء فيديو", variant="primary")
    video = gr.Video(label="الفيديو الناتج")
    btn.click(
        generate_video,
        inputs=[prompt, steps],
        outputs=video,
        api_name="generate_video",
    )

demo.queue(default_concurrency_limit=1).launch()
