"""FastAPI application for Reddit TTS video rendering service."""

import os
import logging
import subprocess
from pathlib import Path
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
import uvicorn

from .models import (
    SRTRequest, SRTResponse,
    RenderRequest, RenderResponse,
    ProbeRequest, ProbeResponse
)
from .srt import generate_srt
from .ffmpeg import build_render_command, execute_ffmpeg, probe_audio


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='{"time":"%(asctime)s","name":"%(name)s","level":"%(levelname)s","message":"%(message)s"}'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup/shutdown lifecycle."""
    logger.info("Starting reddit-tts-worker service...")
    
    # Validate FFmpeg availability
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        logger.info("FFmpeg is available")
    except (FileNotFoundError, subprocess.CalledProcessError):
        logger.error("FFmpeg not found or not working. Service may fail.")
    
    yield
    
    logger.info("Shutting down reddit-tts-worker service...")


app = FastAPI(
    title="Reddit TTS Video Worker",
    description="FFmpeg-based video rendering service for automated Reddit content",
    version="0.1.0",
    lifespan=lifespan
)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok", "service": "reddit-tts-worker"}


@app.post("/srt", response_model=SRTResponse)
async def generate_srt_endpoint(request: SRTRequest):
    """
    Generate SRT subtitle file from text blocks.
    
    Args:
        request: SRT generation parameters
        
    Returns:
        Generated SRT content
    """
    try:
        logger.info(f"Generating SRT for {len(request.blocks)} blocks, duration={request.duration_sec}s")
        
        srt_content = generate_srt(
            blocks=request.blocks,
            duration_sec=request.duration_sec,
            min_segment_sec=request.min_segment_sec
        )
        
        return SRTResponse(srt=srt_content)
    
    except ValueError as e:
        logger.error(f"SRT generation validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"SRT generation failed: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate SRT: {str(e)}"
        )


@app.post("/render", response_model=RenderResponse)
async def render_video(request: RenderRequest):
    """
    Render vertical video from voice, music, background, and subtitles.
    
    Args:
        request: Render parameters
        
    Returns:
        Render result with output path
    """
    try:
        logger.info(f"Rendering video to {request.out_path}")
        
        # Validate inputs
        params = request.model_dump()
        
        # Build FFmpeg command
        cmd = build_render_command(params)
        logger.info(f"Executing FFmpeg: {' '.join(cmd[:10])}...")
        
        # Execute rendering
        returncode, stdout, stderr = execute_ffmpeg(cmd, timeout=600)
        
        if returncode != 0:
            logger.error(f"FFmpeg failed with return code {returncode}: {stderr}")
            return RenderResponse(
                ok=False,
                error=f"FFmpeg error: {stderr[:500]}"
            )
        
        # Verify output exists
        if not os.path.exists(request.out_path):
            logger.error(f"Output file not created: {request.out_path}")
            return RenderResponse(
                ok=False,
                error="Output file was not created"
            )
        
        file_size = os.path.getsize(request.out_path)
        logger.info(f"Video rendered successfully: {request.out_path} ({file_size} bytes)")
        
        return RenderResponse(
            ok=True,
            out=request.out_path
        )
    
    except FileNotFoundError as e:
        logger.error(f"Input file not found: {e}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except TimeoutError as e:
        logger.error(f"Render timeout: {e}")
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Render failed: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to render video: {str(e)}"
        )


@app.post("/probe", response_model=ProbeResponse)
async def probe_audio_endpoint(request: ProbeRequest):
    """
    Probe audio file to get duration and metadata.
    
    Args:
        request: Probe parameters
        
    Returns:
        Audio metadata
    """
    try:
        logger.info(f"Probing audio: {request.audio_path}")
        
        info = probe_audio(request.audio_path)
        
        return ProbeResponse(**info)
    
    except FileNotFoundError as e:
        logger.error(f"Audio file not found: {e}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Probe failed: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to probe audio: {str(e)}"
        )


def main():
    """Main entry point for the service."""
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8080,
        log_level="info",
        reload=False
    )


if __name__ == "__main__":
    main()

