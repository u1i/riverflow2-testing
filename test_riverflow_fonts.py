#!/usr/bin/env python3
"""
Test script for Riverflow v2 Pro model with Google Fonts on OpenRouter.
"""

import os
import base64
import requests
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in .env file")

# OpenRouter API endpoint
URL = "https://openrouter.ai/api/v1/chat/completions"

# Headers
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Font URL - using ngrok HTTPS tunnel
FONT_URL = "https://7de59cc48054.ngrok-free.app/Jost-VariableFont_wght.ttf"

# Payload with font_inputs
payload = {
    "model": "sourceful/riverflow-v2-pro",
    "messages": [
        {
            "role": "user",
            "content": "Create a 1950s retro advertisement poster for a vacuum cleaner. Use bold Jost font (similar to Futura) for the main headline 'AERO-VAC 2000' at the top, with a tagline 'The Future of Clean is Here!' below it. Style it like a classic 1950s magazine ad with chrome streamlined vacuum design, atomic starbursts, pastel pink and mint green colors, and mid-century modern aesthetic. Include 1950s elements like boomerang shapes, sunburst clocks, and sleek household glamour."
        }
    ],
    "image_config": {
        "aspect_ratio": "1:1",
        "font_inputs": [
            {
                "font_url": FONT_URL,
                "text": "AERO-VAC 2000"
            }
        ]
    }
}

def main():
    print("Generating image with Riverflow v2 Pro and Google Fonts...")
    print(f"URL: {URL}")
    print(f"API Key loaded: {'Yes' if API_KEY else 'No'}")
    print(f"Payload model: {payload['model']}")
    
    response = requests.post(URL, headers=headers, json=payload)
    
    # Debug: print status and response
    print(f"Status code: {response.status_code}")
    if response.status_code != 200:
        print(f"Response text: {response.text}")
    
    response.raise_for_status()
    
    result = response.json()
    
    if result.get("choices"):
        message = result["choices"][0]["message"]
        print(f"\nAssistant response: {message.get('content', 'No text content')}")
        
        if message.get("images"):
            for i, image in enumerate(message["images"]):
                image_url = image["image_url"]["url"]
                
                # Save the base64 image
                if image_url.startswith("data:image"):
                    # Extract base64 data
                    base64_data = image_url.split(",")[1]
                    image_data = base64.b64decode(base64_data)
                    
                    filename = f"generated_image_{i+1}.png"
                    with open(filename, "wb") as f:
                        f.write(image_data)
                    
                    print(f"\nSaved image to: {filename}")
        else:
            print("\nNo images in response")
            print(f"Full response: {result}")
    else:
        print(f"Error: {result}")

if __name__ == "__main__":
    main()
