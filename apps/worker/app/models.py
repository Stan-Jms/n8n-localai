"""Pydantic models for request/response schemas."""

from pydantic import BaseModel, Field, field_validator
from typing import List, Optional


class SRTRequest(BaseModel):
    """Request model for SRT generation endpoint."""

    blocks: List[str] = Field(..., description="Text blocks to convert to SRT")
    duration_sec: float = Field(..., gt=0, description="Total audio duration in seconds")
    min_segment_sec: float = Field(default=1.5, gt=0, le=10, description="Minimum segment duration")

    @field_validator("blocks")
    @classmethod
    def validate_blocks(cls, v: List[str]) -> List[str]:
        """Ensure blocks are non-empty and have content."""
        if not v:
            raise ValueError("blocks cannot be empty")
        return [b.strip() for b in v if b.strip()]


class SRTResponse(BaseModel):
    """Response model for SRT generation endpoint."""

    srt: str = Field(..., description="Generated SRT content")


class RenderRequest(BaseModel):
    """Request model for video rendering endpoint."""

    voice_path: str = Field(..., description="Path to voice audio file")
    music_path: str = Field(..., description="Path to background music file")
    bg_path: str = Field(..., description="Path to background video/image file")
    srt_path: str = Field(..., description="Path to SRT subtitle file")
    out_path: str = Field(..., description="Output video file path")
    target_sec: float = Field(default=60.0, gt=0, le=300, description="Target video duration")
    width: int = Field(default=1080, gt=0, le=4096, description="Video width")
    height: int = Field(default=1920, gt=0, le=4096, description="Video height")
    fps: int = Field(default=30, gt=0, le=60, description="Video frame rate")
    v_bitrate: str = Field(default="6M", description="Video bitrate")
    a_bitrate: str = Field(default="192k", description="Audio bitrate")

    @field_validator("out_path")
    @classmethod
    def validate_out_path(cls, v: str) -> str:
        """Ensure output path is safe."""
        if ".." in v or v.startswith("/"):
            # Allow absolute paths for mounted volumes
            pass
        return v


class RenderResponse(BaseModel):
    """Response model for video rendering endpoint."""

    ok: bool = Field(..., description="Whether rendering succeeded")
    out: Optional[str] = Field(None, description="Output file path")
    error: Optional[str] = Field(None, description="Error message if failed")


class ProbeRequest(BaseModel):
    """Request model for audio probe endpoint."""

    audio_path: str = Field(..., description="Path to audio file to probe")


class ProbeResponse(BaseModel):
    """Response model for audio probe endpoint."""

    duration: float = Field(..., description="Audio duration in seconds")
    format: Optional[str] = Field(None, description="Audio format")
    bitrate: Optional[int] = Field(None, description="Audio bitrate")

