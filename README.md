# Riverflow v2 Pro + Google Fonts Image Generation

![Generated Image](generated_image_1.png)

*A 1950s retro-style vacuum cleaner advertisement generated with the Jost font rendered directly in the image*

## The Big Deal: Real Font Rendering in AI Images

Text rendering has always been a major pain point for image generation models. You've seen it — gibberish text, misspelled words, characters that look almost right but are completely wrong. It's been a fundamental limitation of diffusion models.

**This changes that.**

Riverflow v2 Pro (and v2 Fast) on OpenRouter now support `font_inputs` — a way to specify actual font files (TTF/OTF) that get rendered into your generated images. The model uses the real font geometry instead of trying to hallucinate text shapes.

### Why This Matters

- **Accurate typography**: Brand names, headlines, and text appear correctly spelled and styled
- **Consistent branding**: Use your actual brand fonts in generated marketing materials
- **No more "AI gibberish" text**: The font file provides the ground truth for letterforms
- **Design workflow integration**: Generate mockups with real fonts, not approximations

## What This Demo Shows

This project demonstrates generating a retro 1950s advertisement poster with:

- **Model**: `sourceful/riverflow-v2-pro` (the only models that support `font_inputs`)
- **Font**: [Jost](https://fonts.google.com/specimen/Jost) — a geometric sans-serif similar to Futura
- **Output**: Square (1:1) retro vacuum cleaner ad with "AERO-VAC 2000" headline

## Setup

### 1. Get a Font File

Download a font from Google Fonts or elsewhere. This demo uses Jost:

```bash
# Download Jost variable font
wget https://github.com/google/fonts/raw/main/ofl/jost/Jost-VariableFont_wght.ttf
```

Or use any `.ttf` or `.otf` file you have rights to use.

### 2. Make the Font Accessible

The `font_url` in the API request must be **publicly accessible via HTTPS**. Local files won't work.

**Option A: Use a public CDN URL** (if available)

**Option B: Serve locally with HTTPS tunnel** (what this demo uses)

```bash
# Terminal 1: Start local HTTP server
python -m http.server 8000

# Terminal 2: Create HTTPS tunnel with ngrok
ngrok http 8000

# Use the ngrok HTTPS URL in your script
FONT_URL = "https://<your-ngrok-id>.ngrok-free.app/Jost-VariableFont_wght.ttf"
```

### 3. Configure Environment

Create a `.env` file:

```bash
OPENROUTER_API_KEY=your_key_here
```

### 4. Install & Run

```bash
# Setup virtual environment
python -m venv .
source ./bin/activate  # On Windows: .\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the generator
python test_riverflow_fonts.py
```

## Key Code Structure

```python
payload = {
    "model": "sourceful/riverflow-v2-pro",  # Required: only Riverflow supports font_inputs
    "messages": [
        {
            "role": "user",
            "content": "Create a 1950s retro advertisement..."
        }
    ],
    "image_config": {
        "aspect_ratio": "1:1",  # 1:1, 16:9, 4:3, etc.
        "font_inputs": [
            {
                "font_url": "https://your-https-url/font.ttf",
                "text": "HEADLINE TEXT"  # Must match text in your prompt!
            }
        ]
    }
}
```

### Important Tips

1. **The `text` field must match your prompt**: Include the exact text in your prompt and describe the font, size, color, and position
2. **HTTPS only**: The font URL must be HTTPS (localhost HTTP will fail)
3. **Font limits**: Maximum 2 font inputs per request, $0.03 per font input
4. **Models**: Only `sourceful/riverflow-v2-pro` and `sourceful/riverflow-v2-fast` support this feature

## Files

- `test_riverflow_fonts.py` — Main generation script
- `requirements.txt` — Python dependencies
- `.env` — Your OpenRouter API key (not committed)
- `.gitignore` — Excludes fonts, images, and sensitive files
- `generated_image_1.png` — Latest generated image

## Further Reading

- [OpenRouter Image Generation Docs](https://openrouter.ai/docs/guides/overview/multimodal/image-generation)
- [Riverflow v2 Pro on OpenRouter](https://openrouter.ai/sourceful/riverflow-v2-pro)
- [Google Fonts](https://fonts.google.com) — Source for free web fonts

---

**Note**: Font files (`.ttf`, `.otf`) are excluded from git via `.gitignore`. Download your own fonts or use the URLs provided in the setup instructions above.
