import torch
from diffusers import DiffusionPipeline
from PIL import Image

# Device setup
device = "cuda" if torch.cuda.is_available() else "cpu"

# Load diffusion model
pipe = DiffusionPipeline.from_pretrained(
    "rupeshs/LCM-runwayml-stable-diffusion-v1-5",
    torch_dtype=torch.float16 if device == "cuda" else torch.float32
)

pipe = pipe.to(device)

# Speed optimizations
pipe.enable_attention_slicing()


def generate_scene_image(prompt):
    """
    Generate an image from scene text
    """

    with torch.no_grad():

        image = pipe(
            prompt,
            num_inference_steps=4,   # LCM works best with 4-8 steps
            guidance_scale=1
        ).images[0]

    return image
