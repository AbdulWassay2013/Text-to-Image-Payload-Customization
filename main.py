from huggingface_hub import InferenceClient
from datetime import datetime
from PIL import Image
from config import HF_API_KEY

MODELS = [
    "ByteDance/SDXL-Lightning",
    "stabilityai/stable-diffusion-xl-base-1.0",
    "stabilityai/sdxl-turbo",
    "runwayml/stable-diffusion-v1-5",  # Fallback 2
]
client = InferenceClient(api_key=HF_API_KEY)
print(f"Primary Model: {MODELS[0]}")
print("Type quit to Exit")

while True:
    prompt = input("Enter prompt: ")
    if prompt.lower() == "quit":
        break
    if not prompt:
        continue
    print("Generating... ")
    image = None
    for model in MODELS:
        try:
            image = client.text_to_image(prompt, model=model)
            break
        except Exception:
            print("Executing Next")
            continue
    # if we got an image save and display it
    if image:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"generated_{timestamp}.png"
        image.save(filename)
        print(f"Image saved as {filename}")
        image.show()
    else:
        print("Error All Models Failed Check Your API Key")
print("Good Bye")
