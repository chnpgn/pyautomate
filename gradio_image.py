"""The gradio AI image generator module"""

import io
import os
import time
import urllib.parse
import requests
import gradio as gr
from PIL import Image
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


# 1. The Core Logic
def generate_image(prompt, retries=3):
    """Generates an image and yields status updates for Gradio."""
    # Encode prompt to handle spaces and special characters (Fixes Error 400)
    safe_prompt = urllib.parse.quote(prompt)
    url = f"https://gen.pollinations.ai/image/{safe_prompt}?model=flux"

     # 1. Prepare Authorization Header
    api_key = os.getenv("POLLINATIONS_API_KEY")
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    for attempt in range(retries):
        try:
            status_msg = f"Attempt {attempt + 1}: Requesting image..."
            yield None, status_msg

            # Use a timeout to prevent the UI from freezing
            response = requests.get(url, headers=headers, timeout=20)

            if response.status_code == 200:
                # Convert bytes to a PIL Image
                img = Image.open(io.BytesIO(response.content))
                yield img, "Success! Image generated."
                return

            elif response.status_code == 400:
                yield None, "Error 400: Bad Request. Try a simpler prompt."
                return
            else:
                yield None, f"Error {response.status_code}. Retrying..."

            time.sleep(2)

        except requests.RequestException as e:
            yield None, f"Connection failed: {str(e)[:50]}... Retrying..."
            time.sleep(2)

    yield None, f"Failed after {retries} attempts."


# 2. The Gradio Wrapper
def gradio_generate(prompt):
    """Wrapper to handle empty prompts and stream generator results."""
    if not prompt.strip():
        yield None, "Error: Prompt cannot be empty."
        return

    # Iterate through the generator and yield to the UI
    for image, status in generate_image(prompt):
        yield image, status


# 3. The Interface Build
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("## 🎨 Python AI Image Generation")

    with gr.Row():
        with gr.Column():
            prompt_input = gr.Textbox(
                label="Image Prompt",
                placeholder="e.g. A futuristic city in the style of Cyberpunk 2077",
                lines=3,
            )
            generate_btn = gr.Button("Generate Image", variant="primary")

        with gr.Column():
            output_image = gr.Image(label="Result", type="pil")
            status_output = gr.Textbox(label="Status Log", interactive=False)

    # Link the button to the function
    generate_btn.click( # pylint: disable=no-member
        fn=gradio_generate, inputs=prompt_input, outputs=[output_image, status_output]
    )

if __name__ == "__main__":
    demo.launch()
