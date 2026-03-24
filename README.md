# MiniMax API CLI

A simple CLI tool for calling MiniMax's image generation and speech synthesis APIs.

## Prerequisites

- Python 3.10+
- `MINIMAX_API_KEY` environment variable set with your API key

## Installation

```bash
# Clone the repository
git clone git@github.com:dodofk/minimax_api.git
cd minimax_api

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -e .

# Make CLI accessible globally (optional)
ln -s $(pwd)/minimax-api /usr/local/bin/minimax-api
```

## Setup API Key

```bash
export MINIMAX_API_KEY="your_api_key_here"
```

Add this to your shell profile (`~/.zshrc`, `~/.bashrc`) to persist across sessions.

## Usage

### Image Generation (Model: image-01)

```bash
minimax-api image -p "a cute cat" -o output.jpeg
minimax-api image --prompt "landscape" --aspect-ratio 16:9 -o output.png
```

Arguments:
- `--prompt, -p`: Required. Text description for the image
- `--aspect-ratio, -r`: Optional. Aspect ratio (1:1, 16:9, 9:16). Default: 1:1
- `--output, -o`: Optional. Output file path

### Speech Synthesis (Model: speech-2.8-hd)

```bash
minimax-api speech -p "Hello world" -o output.mp3
minimax-api speech --prompt "Welcome!" --voice English_expressive_narrator --speed 1.0 -o output.mp3
```

Arguments:
- `--prompt, -p`: Required. Text to synthesize
- `--voice, -v`: Optional. Voice ID. Default: English_expressive_narrator
- `--speed, -s`: Optional. Speech speed (0.5-2.0). Default: 1.0
- `--output, -o`: Optional. Output file path

## OpenCode Integration

This CLI can be used as an OpenCode skill for AI agents. The skill is located at:
`~/.config/opencode/skills/minimax-api/SKILL.md`

See [OpenCode Skills Documentation](https://opencode.ai/docs/skills) for more info.

## Documentation

- [Image Generation Guide](https://platform.minimax.io/docs/guides/image-generation)
- [Speech Synthesis Guide](https://platform.minimax.io/docs/guides/speech-t2a-websocket)
- [MiniMax Platform](https://platform.minimax.io)
