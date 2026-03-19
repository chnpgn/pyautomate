"""The AI images generator module"""

from datetime import datetime
import os
import uuid
import time
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def generate_image(prompt, save_path, retries=3):
    """Generates a single image with Bearer Token authorization."""

    # 1. Prepare Authorization Header
    api_key = os.getenv("POLLINATIONS_API_KEY")
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    # 2. Setup URL
    unique_id = str(uuid.uuid4())[:8]
    clean_prompt = prompt.replace(" ", "-")
    url = f"https://gen.pollinations.ai/image/{clean_prompt}-{unique_id}?model=flux"

    for attempt in range(retries):
        try:
            # Pass the headers into the request
            response = requests.get(url, headers=headers, stream=True, timeout=30)

            if response.status_code == 200:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                image_path = os.path.join(save_path, f"img_{timestamp}_{unique_id}.png")

                with open(image_path, "wb") as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)

                # Success: Return path AFTER file is fully written
                return image_path

            elif response.status_code == 401:
                print("Error: 401 Unauthorized. Check your API key in .env")
                return None
            elif response.status_code == 400:
                # Most APIs send a JSON body explaining the error
                try:
                    error_details = response.json()
                    print(f"Server says: {error_details}")
                except Exception:
                    print(f"Status 400: The server rejected the URL: {url}")

            else:
                print(f"Error: Status code {response.status_code}. Retrying...")
                time.sleep(2)

        except requests.RequestException as e:
            print(f"Request failed: {e}. Retrying {attempt + 1}/{retries}...")
            time.sleep(2)

    return None


def generate_all_images(prompt, save_path, num_images):
    """Orchestrates bulk generation."""
    print(f"\n🚀 Generating {num_images} images... please wait.")
    os.makedirs(save_path, exist_ok=True)

    for i in range(num_images):
        image_path = generate_image(prompt, save_path)
        if image_path:
            print(f"[{i+1}/{num_images}] Saved: {image_path}")
        else:
            print(f"[!] Failed to generate image {i+1}")


if __name__ == "__main__":
    SAVE_PATH = "generated_images"

    user_prompt = input("Enter your image prompt: ").strip()
    while not user_prompt:
        user_prompt = input("Prompt cannot be empty: ").strip()

    while True:
        try:
            count = int(input("How many images? ").strip())
            if count > 0:
                break
            print("Enter a positive integer.")
        except ValueError:
            print("Enter a valid number.")

    generate_all_images(user_prompt, SAVE_PATH, count)
    print(f"\n✅ Finished. Images added to {SAVE_PATH}.")
