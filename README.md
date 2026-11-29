# CineMagic AI 🎬
**Turn Your Imagination Into Movies**

CineMagic AI is a free-first text-to-video starter built around the public `THUDM/CogVideoX-2b` model.

## Recommended free-first setup
The recommended path is the Google Colab notebook. It attempts to use a Colab GPU when one is available. Free GPU access, quotas, memory limits, and session duration are controlled by Google and are not guaranteed.

## Run in Google Colab
1. Upload the files in this repository to a GitHub repository named `CineMagic-AI`.
2. Open `CineMagic_AI_Colab.ipynb` in Google Colab.
3. Select **Runtime → Change runtime type → GPU**, if a free GPU is offered.
4. Run the notebook cells from top to bottom.
5. Edit the prompt cell, generate a short clip, and download the MP4.

## Files
- `CineMagic_AI_Colab.ipynb` — recommended Colab workflow.
- `app.py` — optional Gradio interface for an environment with a compatible GPU.
- `requirements.txt` — Python dependencies.

## Important
- This model is computationally demanding. A free GPU may be unavailable or may run out of memory.
- This project does not promise unlimited free generation or guaranteed GPU access.
- Do not add private API keys or passwords to this repository.


## Website interface
The repository now includes a lightweight Arabic RTL website (`index.html`, `style.css`, `script.js`). It provides a prompt composer and links to the Colab notebook for GPU video generation. The website itself is static and does not host the model or promise free GPU access.

## Deploy static website for free
Use GitHub Pages: repository Settings → Pages → Deploy from a branch → main → root. Save, then wait for the Pages URL to appear. Alternatively connect this repository to a static hosting provider.
