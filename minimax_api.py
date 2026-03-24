#!/usr/bin/env python3
import argparse
import base64
import os
import sys
import json
import ssl
import asyncio
import tempfile
import shutil

import requests

try:
    import websockets

    WEBSOCKETS_AVAILABLE = True
except ImportError:
    WEBSOCKETS_AVAILABLE = False


API_BASE = "https://api.minimax.io/v1"
WS_URL = "wss://api.minimax.io/ws/v1/t2a_v2"
IMAGE_MODEL = "image-01"
SPEECH_MODEL = "speech-2.8-hd"


def get_api_key():
    key = os.environ.get("MINIMAX_API_KEY")
    if not key:
        print("Error: MINIMAX_API_KEY environment variable not set", file=sys.stderr)
        sys.exit(1)
    return key


def generate_image(prompt: str, aspect_ratio: str = "1:1", output: str = None):
    api_key = get_api_key()
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": IMAGE_MODEL,
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "response_format": "base64",
    }

    print(f"Generating image with model {IMAGE_MODEL}...", file=sys.stderr)
    resp = requests.post(
        f"{API_BASE}/image_generation", headers=headers, json=payload, timeout=120
    )
    resp.raise_for_status()

    images = resp.json()["data"]["image_base64"]
    if not images:
        print("Error: No image returned", file=sys.stderr)
        sys.exit(1)

    image_data = base64.b64decode(images[0])

    if output:
        with open(output, "wb") as f:
            f.write(image_data)
        print(f"Image saved to {output}")
    else:
        ext = "jpeg" if images[0].startswith("/9j/") else "png"
        tmp = tempfile.NamedTemporaryFile(suffix=f".{ext}", delete=False)
        tmp.write(image_data)
        tmp.close()
        print(tmp.name)

    return


async def _synthesize_speech_async(
    text: str,
    voice_id: str = "English_expressive_narrator",
    speed: float = 1.0,
    output_path: str = None,
):
    api_key = get_api_key()
    headers = {"Authorization": f"Bearer {api_key}"}

    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    ws = await websockets.connect(WS_URL, additional_headers=headers, ssl=ssl_context)

    try:
        connected = json.loads(await ws.recv())
        if connected.get("event") != "connected_success":
            raise Exception("Failed to connect")

        start_msg = {
            "event": "task_start",
            "model": SPEECH_MODEL,
            "voice_setting": {
                "voice_id": voice_id,
                "speed": speed,
                "vol": 1,
                "pitch": 0,
                "english_normalization": False,
            },
            "audio_setting": {
                "sample_rate": 32000,
                "bitrate": 128000,
                "format": "mp3",
                "channel": 1,
            },
        }
        await ws.send(json.dumps(start_msg))
        resp = json.loads(await ws.recv())
        if resp.get("event") != "task_started":
            raise Exception("Failed to start task")

        await ws.send(json.dumps({"event": "task_continue", "text": text}))

        audio_data = b""
        while True:
            msg = json.loads(await ws.recv())
            if "data" in msg and "audio" in msg["data"] and msg["data"]["audio"]:
                audio_data += bytes.fromhex(msg["data"]["audio"])
            if msg.get("is_final"):
                break

        await ws.send(json.dumps({"event": "task_finish"}))

        if output_path:
            with open(output_path, "wb") as f:
                f.write(audio_data)
            print(f"Audio saved to {output_path}")
        else:
            tmp = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
            tmp.write(audio_data)
            tmp.close()
            print(tmp.name)

    finally:
        await ws.close()


def synthesize_speech(
    text: str,
    voice_id: str = "English_expressive_narrator",
    speed: float = 1.0,
    output: str = None,
):
    if not WEBSOCKETS_AVAILABLE:
        print(
            "Error: websocket-client package required. Install with: pip install websocket-client",
            file=sys.stderr,
        )
        sys.exit(1)
    asyncio.run(_synthesize_speech_async(text, voice_id, speed, output))


def main():
    parser = argparse.ArgumentParser(prog="minimax-api", description="MiniMax API CLI")
    sub = parser.add_subparsers(dest="type", required=True)

    img = sub.add_parser("image", help="Generate image from text")
    img.add_argument("--prompt", "-p", required=True, help="Image prompt")
    img.add_argument(
        "--aspect-ratio",
        "-r",
        default="1:1",
        help="Aspect ratio (e.g., 1:1, 16:9, 9:16)",
    )
    img.add_argument("--output", "-o", help="Output file path")

    sp = sub.add_parser("speech", help="Synthesize speech from text")
    sp.add_argument("--prompt", "-p", required=True, help="Text to synthesize")
    sp.add_argument(
        "--voice", "-v", default="English_expressive_narrator", help="Voice ID"
    )
    sp.add_argument("--speed", "-s", type=float, default=1.0, help="Speech speed")
    sp.add_argument("--output", "-o", help="Output file path")

    args = parser.parse_args()

    if args.type == "image":
        generate_image(args.prompt, args.aspect_ratio, args.output)
    elif args.type == "speech":
        synthesize_speech(args.prompt, args.voice, args.speed, args.output)


if __name__ == "__main__":
    main()
