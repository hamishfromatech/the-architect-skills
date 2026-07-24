# FFmpeg Reference Guide

## Overview

The `ffmpeg_processor.py` script provides fast, direct FFmpeg operations for common video editing tasks. Unlike the MoviePy-based `video_builder.py`, this module calls FFmpeg through `subprocess`, making it lightweight and suitable for batch operations that do not require complex composition.

## Installation

FFmpeg must be installed and available on your system PATH. MoviePy is **not** required to use the direct FFmpeg processor.

- **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add the `bin` folder to PATH.
- **macOS**: `brew install ffmpeg`
- **Linux**: `sudo apt install ffmpeg`

`ffprobe` is used for reading video metadata and is included with FFmpeg.

## Runtime Dependency Handling

At import time the module checks for `ffmpeg` and `ffprobe` binaries:

- `HAS_FFMPEG` is `True` when `ffmpeg` is on PATH.
- `HAS_FFPROBE` is `True` when `ffprobe` is on PATH.

If a function needs FFmpeg and it is missing, it raises:

```
RuntimeError: FFmpeg is required. Install it and ensure it is on your PATH...
```

## Functions

### `get_video_info(input_path)`

Extract duration, resolution, FPS, video codec, and audio codec.

```python
from scripts.ffmpeg_processor import get_video_info

info = get_video_info("input.mp4")
print(info.duration, info.width, info.height, info.fps, info.codec)
```

### `transcode_video(input_path, output_path, options=None)`

Transcode or re-encode a video.

```python
from scripts.ffmpeg_processor import transcode_video, TranscodeOptions

options = TranscodeOptions(
    resolution=(1280, 720),
    fps=30,
    video_codec="libx264",
    audio_codec="aac",
)
transcode_video("input.mp4", "output.mp4", options)
```

### `trim_video(input_path, output_path, start, end=None, options=None, fast_copy=False)`

Extract a segment from a video.

```python
from scripts.ffmpeg_processor import trim_video

# Precise re-encoded trim
trim_video("input.mp4", "segment.mp4", start=10.0, end=30.0)

# Faster stream-copy trim (less precise cut points)
trim_video("input.mp4", "segment.mp4", start=10.0, end=30.0, fast_copy=True)
```

### `concat_videos(input_paths, output_path)`

Concatenate multiple videos into one. Files are joined in the order provided.

```python
from scripts.ffmpeg_processor import concat_videos

concat_videos(["part1.mp4", "part2.mp4"], "combined.mp4")
```

### `extract_audio(input_path, output_path)`

Extract the audio stream without re-encoding.

```python
from scripts.ffmpeg_processor import extract_audio

extract_audio("video.mp4", "audio.aac")
```

### `add_audio_to_video(video_path, audio_path, output_path, loop_audio=False)`

Replace or add an audio track to a video.

```python
from scripts.ffmpeg_processor import add_audio_to_video

add_audio_to_video("video.mp4", "music.mp3", "final.mp4", loop_audio=True)
```

### `create_slideshow(image_paths, output_path, duration_per_image=3.0, fps=24, resolution=(1920, 1080))`

Create a slideshow from a list of images.

```python
from scripts.ffmpeg_processor import create_slideshow

create_slideshow(
    ["img1.jpg", "img2.jpg", "img3.jpg"],
    "slideshow.mp4",
    duration_per_image=3.0,
    fps=24,
    resolution=(1920, 1080),
)
```

### `create_title_card(output_path, title, duration=5.0, fps=24, resolution=(1920, 1080), bg_color="#1e1e3c", text_color="white", font_size=80)`

Create a title card with text on a solid background.

```python
from scripts.ffmpeg_processor import create_title_card

create_title_card("title.mp4", "Quarterly Report", duration=5.0)
```

## Common Options

### TranscodeOptions

| Field | Default | Description |
|-------|---------|-------------|
| `fps` | `None` | Output frame rate |
| `resolution` | `None` | Output resolution `(width, height)` |
| `video_codec` | `"libx264"` | Video codec |
| `audio_codec` | `"aac"` | Audio codec |
| `video_bitrate` | `None` | Video bitrate, e.g. `"5000k"` |
| `audio_bitrate` | `None` | Audio bitrate, e.g. `"128k"` |
| `preset` | `"medium"` | FFmpeg encoding preset |

## Best Practices

1. **Prefer FFmpeg for simple edits**: Use it for trimming, concatenation, slideshows, and audio replacement where no composition is needed.
2. **Use MoviePy for composition**: Overlays, picture-in-picture, and complex timelines still require MoviePy.
3. **Close MoviePy clips**: FFmpeg operations do not hold Python clip objects, so memory usage is lower.
4. **Check binary availability**: Query `HAS_FFMPEG` and `HAS_FFPROBE` before calling FFmpeg functions in user-facing code.
5. **Handle quoted text**: `drawtext` strings with single quotes may need escaping; keep title text simple or sanitize quotes.

## Troubleshooting

### FFmpeg not found

Ensure `ffmpeg` is on PATH:

```bash
ffmpeg -version
```

### ffprobe not found

`ffprobe` is bundled with FFmpeg. Verify it is available:

```bash
ffprobe -version
```

### `drawtext` filter not available

Title cards require FFmpeg built with `libfreetype`. Most official FFmpeg builds include it.

## Related Resources

- FFmpeg documentation: https://ffmpeg.org/documentation.html
- MoviePy reference: `moviepy_guide.md`
- Video examples: `examples/video_examples.md`
