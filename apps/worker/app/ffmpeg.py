"""FFmpeg command generation and execution wrapper."""

import subprocess
import os
from pathlib import Path
from typing import Dict, Any, List, Optional


def build_render_command(params: Dict[str, Any]) -> List[str]:
    """
    Build FFmpeg command for video rendering.

    Args:
        params: Dictionary containing render parameters

    Returns:
        List of command arguments for subprocess
    """
    bg_path = params["bg_path"]
    voice_path = params["voice_path"]
    music_path = params["music_path"]
    srt_path = params["srt_path"]
    out_path = params["out_path"]
    target_sec = params.get("target_sec", 60.0)
    width = params.get("width", 1080)
    height = params.get("height", 1920)
    fps = params.get("fps", 30)
    v_bitrate = params.get("v_bitrate", "6M")
    a_bitrate = params.get("a_bitrate", "192k")

    # Validate input files exist
    for p in [bg_path, voice_path, music_path, srt_path]:
        if not os.path.exists(p):
            raise FileNotFoundError(f"Required file not found: {p}")

    # Build filter complex
    buf_size = _convert_bitrate_to_bytes(v_bitrate)

    # Background video processing
    bg_filter = f"[0:v]scale={width}:-2,setsar=1:1,format=yuv420p,fps={fps}[v0]"

    # Music volume adjustment
    music_filter = f"[2:a]volume=0.6[a_music]"

    # Sidechain compression
    sidechain_filter = "[1:a][a_music]sidechaincompress=threshold=0.05:ratio=8:attack=5:release=300[avoice][amix]"

    # Audio limiting
    voice_limit = "[avoice]alimiter=limit=0.9[a1]"
    mix_limit = "[amix]alimiter=limit=0.9[a2]"

    # Subtitle burn-in
    # Escape single quotes and backslashes in SRT path for FFmpeg
    srt_escaped = srt_path.replace("\\", "\\\\").replace("'", "'\\''")
    subtitle_filter = f"[v0]subtitles='{srt_escaped}':force_style='Fontsize=28,Outline=2,Shadow=1,MarginV=60'[v]"

    filter_complex = ";".join([
        bg_filter,
        music_filter,
        sidechain_filter,
        voice_limit,
        mix_limit,
        subtitle_filter
    ])

    # Build full command
    cmd = [
        "ffmpeg",
        "-y",  # Overwrite output
        "-stream_loop", "-1",
        "-t", str(target_sec),
        "-i", bg_path,
        "-i", voice_path,
        "-i", music_path,
        "-f", "srt",
        "-i", srt_path,
        "-filter_complex", filter_complex,
        "-map", "[v]",
        "-map", "[a1]",
        "-map", "[a2]",
        "-c:v", "libx264",
        "-profile:v", "high",
        "-preset", "veryfast",
        "-b:v", v_bitrate,
        "-maxrate", v_bitrate,
        "-bufsize", str(buf_size),
        "-pix_fmt", "yuv420p",
        "-r", str(fps),
        "-c:a", "aac",
        "-b:a", a_bitrate,
        "-shortest",
        "-t", str(target_sec),
        out_path
    ]

    return cmd


def execute_ffmpeg(cmd: List[str], timeout: int = 600) -> tuple[int, str, str]:
    """
    Execute FFmpeg command and capture output.

    Args:
        cmd: Command arguments list
        timeout: Execution timeout in seconds

    Returns:
        Tuple of (return_code, stdout, stderr)
    """
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        raise TimeoutError(f"FFmpeg command exceeded {timeout}s timeout")
    except FileNotFoundError:
        raise RuntimeError("ffmpeg not found in PATH. Ensure FFmpeg is installed.")


def probe_audio(audio_path: str) -> Dict[str, Any]:
    """
    Probe audio file to get duration and metadata.

    Args:
        audio_path: Path to audio file

    Returns:
        Dictionary with duration, format, bitrate
    """
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration,bit_rate",
        "-of", "json",
        audio_path
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30,
            check=True
        )

        import json
        data = json.loads(result.stdout)

        format_info = data.get("format", {})
        duration = float(format_info.get("duration", 0))
        bitrate = format_info.get("bit_rate")
        if bitrate:
            bitrate = int(bitrate)

        return {
            "duration": duration,
            "format": os.path.splitext(audio_path)[1][1:],
            "bitrate": bitrate
        }
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as e:
        raise RuntimeError(f"Failed to probe audio file: {e}")
    except json.JSONDecodeError:
        raise RuntimeError("Failed to parse ffprobe output")


def _convert_bitrate_to_bytes(bitrate_str: str) -> int:
    """
    Convert bitrate string to bytes for bufsize calculation.

    Args:
        bitrate_str: Bitrate like "6M", "192k"

    Returns:
        Buffer size in bytes
    """
    bitrate_str = bitrate_str.upper()
    if bitrate_str.endswith("M"):
        return int(float(bitrate_str[:-1]) * 1000_000)
    elif bitrate_str.endswith("K"):
        return int(float(bitrate_str[:-1]) * 1000)
    elif bitrate_str.endswith("B"):
        return int(bitrate_str[:-1])
    else:
        # Assume bytes
        return int(bitrate_str)

