"""Smoke tests for video rendering functionality."""

import pytest
from pathlib import Path
import os


@pytest.mark.asyncio
async def test_srt_generation():
    """Test SRT subtitle generation."""
    from app.srt import generate_srt
    
    blocks = [
        "This is the first block of text.",
        "Here's the second block.",
        "And finally, the third block."
    ]
    duration = 30.0
    
    srt_content = generate_srt(blocks, duration)
    
    assert "1" in srt_content
    assert "2" in srt_content
    assert "3" in srt_content
    assert blocks[0] in srt_content
    assert blocks[1] in srt_content
    assert blocks[2] in srt_content
    assert "00:00:00,000" in srt_content
    
    # Check timing
    assert srt_content.count("-->") == 3


def test_ffmpeg_command_building():
    """Test FFmpeg command building."""
    from app.ffmpeg import build_render_command
    
    params = {
        "bg_path": "/tmp/test_bg.mp4",
        "voice_path": "/tmp/test_voice.mp3",
        "music_path": "/tmp/test_music.mp3",
        "srt_path": "/tmp/test_srt.srt",
        "out_path": "/tmp/test_out.mp4",
        "target_sec": 10,
        "width": 1080,
        "height": 1920,
        "fps": 30,
        "v_bitrate": "6M",
        "a_bitrate": "192k"
    }
    
    # Create dummy files to pass existence check
    for key in ["bg_path", "voice_path", "music_path", "srt_path"]:
        Path(params[key]).parent.mkdir(parents=True, exist_ok=True)
        Path(params[key]).touch()
    
    cmd = build_render_command(params)
    
    assert cmd[0] == "ffmpeg"
    assert "-y" in cmd
    assert str(params["target_sec"]) in cmd
    assert params["bg_path"] in cmd
    assert params["voice_path"] in cmd
    assert params["music_path"] in cmd
    assert params["srt_path"] in cmd
    assert params["out_path"] in cmd
    
    # Check filter complex exists
    assert "-filter_complex" in cmd
    
    # Cleanup
    for key in ["bg_path", "voice_path", "music_path", "srt_path"]:
        os.remove(params[key])


def test_srt_time_formatting():
    """Test SRT timestamp formatting."""
    from app.srt import _seconds_to_srt_time
    
    # Test various times
    assert _seconds_to_srt_time(0) == "00:00:00,000"
    assert _seconds_to_srt_time(1) == "00:00:01,000"
    assert _seconds_to_srt_time(61) == "00:01:01,000"
    assert _seconds_to_srt_time(3661) == "01:01:01,000"
    
    # Test milliseconds
    result = _seconds_to_srt_time(12.345)
    assert "12" in result
    assert "345" in result


@pytest.mark.integration
def test_full_render_pipeline():
    """Integration test: full render pipeline with demo assets."""
    # Skip if demo assets don't exist
    demo_dir = Path("/data/assets/demo")
    if not demo_dir.exists():
        pytest.skip("Demo assets not found")
    
    voice = demo_dir / "voice.mp3"
    music = demo_dir / "music.mp3"
    bg = demo_dir / "bg.mp4"
    srt = demo_dir / "subs.srt"
    
    if not all(f.exists() for f in [voice, music, bg, srt]):
        pytest.skip("Missing demo assets")
    
    from app.ffmpeg import build_render_command, execute_ffmpeg
    
    params = {
        "bg_path": str(bg),
        "voice_path": str(voice),
        "music_path": str(music),
        "srt_path": str(srt),
        "out_path": "/data/output/test_smoke.mp4",
        "target_sec": 10,
        "width": 1080,
        "height": 1920,
        "fps": 30,
        "v_bitrate": "2M",  # Lower for faster tests
        "a_bitrate": "128k"
    }
    
    # Ensure output directory exists
    Path("/data/output").mkdir(parents=True, exist_ok=True)
    
    cmd = build_render_command(params)
    returncode, stdout, stderr = execute_ffmpeg(cmd, timeout=120)
    
    assert returncode == 0, f"FFmpeg failed: {stderr}"
    assert Path(params["out_path"]).exists(), "Output file not created"
    assert Path(params["out_path"]).stat().st_size > 0, "Output file is empty"
    
    # Cleanup
    Path(params["out_path"]).unlink()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

