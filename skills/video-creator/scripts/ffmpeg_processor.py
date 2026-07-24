"""
FFmpeg Processor - Direct FFmpeg operations for video editing.

This module provides fast, dependency-light video operations by calling
FFmpeg directly through subprocess. It complements the MoviePy-based
video_builder.py for tasks where FFmpeg alone is sufficient.
"""

import json
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple


FFMPEG_BINARY = shutil.which("ffmpeg")
FFPROBE_BINARY = shutil.which("ffprobe")
HAS_FFMPEG = FFMPEG_BINARY is not None
HAS_FFPROBE = FFPROBE_BINARY is not None


@dataclass
class VideoInfo:
    """Metadata extracted from a video file."""
    path: str
    duration: Optional[float]
    width: Optional[int]
    height: Optional[int]
    fps: Optional[float]
    codec: Optional[str]
    audio_codec: Optional[str]


@dataclass
class TranscodeOptions:
    """Options for transcoding or trimming a video."""
    fps: Optional[int] = None
    resolution: Optional[Tuple[int, int]] = None
    video_codec: str = "libx264"
    audio_codec: str = "aac"
    video_bitrate: Optional[str] = None
    audio_bitrate: Optional[str] = None
    preset: str = "medium"


def _ensure_ffmpeg() -> None:
    """Raise a clear error if FFmpeg is not available."""
    if not HAS_FFMPEG:
        raise RuntimeError(
            "FFmpeg is required. Install it and ensure it is on your PATH:\n"
            "  Windows: download from ffmpeg.org and add to PATH\n"
            "  macOS: brew install ffmpeg\n"
            "  Linux: sudo apt install ffmpeg"
        )


def _run_ffmpeg(args: List[str]) -> None:
    """Run FFmpeg with the supplied arguments and raise on failure."""
    _ensure_ffmpeg()
    command = [FFMPEG_BINARY, "-y", "-loglevel", "error"] + args
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(
            f"FFmpeg failed ({result.returncode}): {result.stderr.strip()}"
        )


def _run_ffprobe(args: List[str]) -> str:
    """Run ffprobe and return stdout, raising on failure."""
    if not HAS_FFPROBE:
        raise RuntimeError(
            "ffprobe is required. It is included with FFmpeg; ensure FFmpeg is installed."
        )
    command = [FFPROBE_BINARY] + args
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(
            f"ffprobe failed ({result.returncode}): {result.stderr.strip()}"
        )
    return result.stdout


def get_video_info(input_path: str) -> VideoInfo:
    """
    Extract metadata from a video file using ffprobe.

    Args:
        input_path: Path to the video file

    Returns:
        VideoInfo with duration, resolution, fps, and codecs
    """
    if not HAS_FFPROBE:
        raise RuntimeError(
            "ffprobe is required to read video metadata. It is included with FFmpeg."
        )

    args = [
        "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,codec_name",
        "-show_entries", "format=duration",
        "-of", "json",
        input_path,
    ]
    output = _run_ffprobe(args)
    data = json.loads(output)

    stream = data.get("streams", [{}])[0]
    fmt = data.get("format", {})

    duration = _parse_float(fmt.get("duration"))
    width = stream.get("width")
    height = stream.get("height")
    fps = _parse_fps(stream.get("r_frame_rate"))
    codec = stream.get("codec_name")

    audio_codec: Optional[str] = None
    audio_data = _run_ffprobe([
        "-v", "error",
        "-select_streams", "a:0",
        "-show_entries", "stream=codec_name",
        "-of", "json",
        input_path,
    ])
    audio_streams = json.loads(audio_data).get("streams", [])
    if audio_streams:
        audio_codec = audio_streams[0].get("codec_name")

    return VideoInfo(
        path=input_path,
        duration=duration,
        width=width,
        height=height,
        fps=fps,
        codec=codec,
        audio_codec=audio_codec,
    )


def _parse_float(value: Optional[str]) -> Optional[float]:
    """Parse a string to float, returning None on failure."""
    if value is None:
        return None
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def _parse_fps(fps_str: Optional[str]) -> Optional[float]:
    """Parse FFmpeg frame rate fraction string (e.g., '30000/1001')."""
    if not fps_str:
        return None
    if "/" in fps_str:
        num, den = fps_str.split("/", 1)
        try:
            return float(num) / float(den)
        except (ValueError, ZeroDivisionError):
            return None
    return _parse_float(fps_str)


def _build_video_filters(options: TranscodeOptions) -> List[str]:
    """Build -vf filter arguments from transcode options."""
    filters: List[str] = []
    if options.resolution:
        width, height = options.resolution
        filters.append(f"scale={width}:{height}")
    if options.fps:
        filters.append(f"fps={options.fps}")
    if not filters:
        return []
    return ["-vf", ",".join(filters)]


def transcode_video(
    input_path: str,
    output_path: str,
    options: Optional[TranscodeOptions] = None,
) -> str:
    """
    Transcode a video file with optional resizing and re-encoding.

    Args:
        input_path: Source video path
        output_path: Destination video path
        options: Encoding options

    Returns:
        Path to the output file
    """
    options = options or TranscodeOptions()
    args: List[str] = ["-i", input_path]
    args.extend(_build_video_filters(options))
    args.extend(["-c:v", options.video_codec, "-c:a", options.audio_codec])
    if options.video_bitrate:
        args.extend(["-b:v", options.video_bitrate])
    if options.audio_bitrate:
        args.extend(["-b:a", options.audio_bitrate])
    args.extend(["-preset", options.preset, output_path])
    _run_ffmpeg(args)
    return output_path


def trim_video(
    input_path: str,
    output_path: str,
    start: float,
    end: Optional[float] = None,
    options: Optional[TranscodeOptions] = None,
    fast_copy: bool = False,
) -> str:
    """
    Extract a segment from a video file.

    Args:
        input_path: Source video path
        output_path: Output segment path
        start: Start time in seconds
        end: End time in seconds (None means until the end)
        options: Encoding options
        fast_copy: Use stream copy for speed (less precise cut points)

    Returns:
        Path to the output file
    """
    options = options or TranscodeOptions()
    args: List[str] = ["-ss", str(start), "-i", input_path]
    if end is not None:
        args.extend(["-to", str(end)])

    if fast_copy:
        args.extend(["-c", "copy"])
    else:
        args.extend(["-c:v", options.video_codec, "-c:a", options.audio_codec])
        if options.video_bitrate:
            args.extend(["-b:v", options.video_bitrate])
        if options.audio_bitrate:
            args.extend(["-b:a", options.audio_bitrate])
        args.extend(["-preset", options.preset])

    args.extend(_build_video_filters(options))
    args.append(output_path)
    _run_ffmpeg(args)
    return output_path


def concat_videos(input_paths: List[str], output_path: str) -> str:
    """
    Concatenate multiple video files into one using FFmpeg's concat demuxer.

    Args:
        input_paths: List of video file paths
        output_path: Output concatenated video path

    Returns:
        Path to the output file
    """
    if not input_paths:
        raise ValueError("At least one input video is required")

    concat_file = Path(output_path).with_suffix(".concat.txt")
    concat_file.write_text(
        "\n".join(f"file '{Path(p).resolve().as_posix()}'" for p in input_paths),
        encoding="utf-8",
    )

    try:
        _run_ffmpeg([
            "-f", "concat",
            "-safe", "0",
            "-i", str(concat_file),
            "-c", "copy",
            output_path,
        ])
    finally:
        concat_file.unlink(missing_ok=True)

    return output_path


def extract_audio(input_path: str, output_path: str) -> str:
    """
    Extract the audio stream from a video file.

    Args:
        input_path: Source video path
        output_path: Output audio path

    Returns:
        Path to the output audio file
    """
    _run_ffmpeg(["-i", input_path, "-vn", "-acodec", "copy", output_path])
    return output_path


def add_audio_to_video(
    video_path: str,
    audio_path: str,
    output_path: str,
    loop_audio: bool = False,
) -> str:
    """
    Replace or add an audio track to a video.

    Args:
        video_path: Source video path
        audio_path: Audio file path
        output_path: Output video path
        loop_audio: Whether to loop audio if shorter than video

    Returns:
        Path to the output file
    """
    audio_filter = "aloop=loop=-1:size=0" if loop_audio else "anull"
    _run_ffmpeg([
        "-i", video_path,
        "-i", audio_path,
        "-shortest",
        "-filter_complex", f"[1:a]{audio_filter}[a]",
        "-map", "0:v:0",
        "-map", "[a]",
        "-c:v", "copy",
        "-c:a", "aac",
        output_path,
    ])
    return output_path


def create_slideshow(
    image_paths: List[str],
    output_path: str,
    duration_per_image: float = 3.0,
    fps: int = 24,
    resolution: Tuple[int, int] = (1920, 1080),
) -> str:
    """
    Create a slideshow video from a list of images.

    Args:
        image_paths: List of image file paths
        output_path: Output video path
        duration_per_image: Seconds each image is shown
        fps: Output frames per second
        resolution: Output resolution (width, height)

    Returns:
        Path to the output file
    """
    if not image_paths:
        raise ValueError("At least one image is required")

    width, height = resolution
    inputs: List[str] = []
    for path in image_paths:
        inputs.extend(["-loop", "1", "-t", str(duration_per_image), "-i", path])

    filter_parts: List[str] = []
    for idx in range(len(image_paths)):
        filter_parts.append(
            f"[{idx}:v]scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps}[v{idx}]"
        )
    concat_inputs = "".join(f"[v{i}]" for i in range(len(image_paths)))
    filter_parts.append(
        f"{concat_inputs}concat=n={len(image_paths)}:v=1:a=0[outv]"
    )

    args = inputs + ["-filter_complex", ";".join(filter_parts)]
    args.extend(["-map", "[outv]", "-c:v", "libx264", "-pix_fmt", "yuv420p", output_path])
    _run_ffmpeg(args)
    return output_path


def create_title_card(
    output_path: str,
    title: str,
    duration: float = 5.0,
    fps: int = 24,
    resolution: Tuple[int, int] = (1920, 1080),
    bg_color: str = "#1e1e3c",
    text_color: str = "white",
    font_size: int = 80,
) -> str:
    """
    Create a simple title card video with text on a solid background.

    Args:
        output_path: Output video path
        title: Title text
        duration: Duration in seconds
        fps: Frames per second
        resolution: Output resolution (width, height)
        bg_color: Background color hex string
        text_color: Text color name or hex string
        font_size: Font size in points

    Returns:
        Path to the output file
    """
    width, height = resolution
    drawtext = (
        f"drawtext=text='{title}':fontcolor={text_color}:fontsize={font_size}:"
        f"x=(w-text_w)/2:y=(h-text_h)/2"
    )
    _run_ffmpeg([
        "-f", "lavfi",
        "-i", f"color=c={bg_color}:s={width}x{height}:d={duration}:r={fps}",
        "-vf", drawtext,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-r", str(fps),
        output_path,
    ])
    return output_path


if __name__ == "__main__":
    # Example usage
    import tempfile

    if not HAS_FFMPEG:
        print("FFmpeg not found on PATH; skipping examples")
        raise SystemExit

    output = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
    card = create_title_card(output, "FFmpeg Title Card", duration=2.0)
    print(f"Created title card: {card}")

    info = get_video_info(card)
    print(f"Duration: {info.duration}s, Resolution: {info.width}x{info.height}, FPS: {info.fps}")
