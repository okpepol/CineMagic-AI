---
title: CineMagic AI Kids
emoji: 🎬
colorFrom: blue
colorTo: yellow
sdk: gradio
sdk_version: 5.50.0
python_version: 3.10.13
app_file: app.py
pinned: false
---

# CineMagic AI Kids — ZeroGPU test

This experimental Space uses CogVideoX-2B for short, child-friendly video clips.

## Setup

1. Create a Gradio Space.
2. In the Space hardware settings, explicitly select **ZeroGPU**. The README metadata does not assign hardware automatically.
3. Keep the Space public for the initial website integration test. Do not add paid hardware or billing.

Free personal accounts can host up to two ZeroGPU Spaces only when the account is in good standing, its email is verified, and the account is older than 30 days. If this account is newer, wait for eligibility rather than upgrading or adding a payment method.

## Generation

- Uses the original `THUDM/CogVideoX-2b` model ID (which currently redirects to the maintained `zai-org/CogVideoX-2b` repository).
- Default generation is deliberately small: 49 frames, 480×720, 12 steps.
- The initial public API request cap is 90 seconds to fit below the documented 2-minute unauthenticated daily ZeroGPU quota. The first live test must confirm that generation finishes within this cap.
- `generate_video` is exposed as a stable Gradio API endpoint for the website adapter.
- Free ZeroGPU eligibility, queue time, and daily quota are limited and not guaranteed.

The files `app.py` and `requirements.txt` must be at the root of the Hugging Face Space repository.
