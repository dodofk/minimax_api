---
name: minimax-api
description: Generate images from text prompts or synthesize speech using MiniMax APIs
license: MIT
compatibility: opencode
metadata:
  type: generation
  models: image-01, speech-2.8-hd
---

## What I do

Call the MiniMax API CLI (`minimax-api`) to generate images from text or synthesize speech from text.

## When to use me

Use this when you need to:
- Generate images from a text description (e.g., "a cute cat", "landscape with mountains")
- Synthesize speech from text (e.g., convert a message to audio)

## Commands

### Image Generation

```bash
minimax-api image -p "your prompt here" -o output.jpeg
minimax-api image --prompt "your prompt" --aspect-ratio 16:9 --output image.png
```

Arguments:
- `--prompt, -p`: Required. The text description for the image
- `--aspect-ratio, -r`: Optional. Aspect ratio (e.g., 1:1, 16:9, 9:16). Default: 1:1
- `--output, -o`: Optional. Output file path. If not provided, returns temp file path

### Speech Synthesis

```bash
minimax-api speech -p "your text here" -o output.mp3
minimax-api speech --prompt "your text" --voice English_expressive_narrator --speed 1.0 -o output.mp3
```

Arguments:
- `--prompt, -p`: Required. The text to synthesize
- `--voice, -v`: Optional. Voice ID. Default: English_expressive_narrator
- `--speed, -s`: Optional. Speech speed (0.5-2.0). Default: 1.0
- `--output, -o`: Optional. Output file path. If not provided, returns temp file path

## Requirements

- `MINIMAX_API_KEY` environment variable must be set with a valid API key
- The CLI must be installed and accessible in PATH

## Setup

If the CLI is not available, install it:

1. Clone or copy the minimax-api project to a directory
2. Run the setup/install script to make `minimax-api` command available
3. Set `export MINIMAX_API_KEY="your_api_key"` in your environment

## Output

- For images: Returns the file path of the generated image
- For speech: Returns the file path of the generated audio file

Use the generated files in your project as needed (e.g., attach to responses, save to assets, etc.)
