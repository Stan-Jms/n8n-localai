"""SRT subtitle generation logic."""

from typing import List


def generate_srt(blocks: List[str], duration_sec: float, min_segment_sec: float = 1.5) -> str:
    """
    Generate SRT subtitle file content from text blocks.

    Args:
        blocks: List of text blocks to convert to subtitle segments
        duration_sec: Total audio duration in seconds
        min_segment_sec: Minimum duration per segment

    Returns:
        SRT file content as string
    """
    if not blocks:
        raise ValueError("blocks cannot be empty")
    if duration_sec <= 0:
        raise ValueError("duration_sec must be positive")

    num_blocks = len(blocks)
    srt_lines: List[str] = []

    for i, block in enumerate(blocks):
        # Calculate segment duration
        if num_blocks == 1:
            seg_duration = duration_sec
        else:
            # Distribute time evenly, but ensure min_segment_sec
            base_seg_duration = duration_sec / num_blocks
            seg_duration = max(base_seg_duration, min_segment_sec)

        # Handle last segment to fit total duration
        if i == num_blocks - 1:
            # Use remaining time to avoid overflow
            pass
        else:
            # Use calculated duration
            pass

        # Calculate timestamps
        start_time = _calculate_start_time(i, duration_sec, num_blocks, min_segment_sec)
        end_time = _calculate_end_time(i, duration_sec, num_blocks, min_segment_sec)

        # Format SRT entry
        srt_lines.append(str(i + 1))
        srt_lines.append(f"{start_time} --> {end_time}")
        srt_lines.append(block)
        srt_lines.append("")  # Empty line between entries

    return "\n".join(srt_lines)


def _calculate_start_time(index: int, total_dur: float, num_blocks: int, min_seg: float) -> str:
    """Calculate start timestamp for a segment."""
    if index == 0:
        return "00:00:00,000"

    # Distribute time with minimum constraint
    if num_blocks == 1:
        return "00:00:00,000"

    # Simpler approach: equal distribution
    start_sec = (total_dur / num_blocks) * index
    return _seconds_to_srt_time(start_sec)


def _calculate_end_time(index: int, total_dur: float, num_blocks: int, min_seg: float) -> str:
    """Calculate end timestamp for a segment."""
    if index == num_blocks - 1:
        # Last segment ends at total duration
        return _seconds_to_srt_time(total_dur)

    # Calculate end based on start of next segment
    end_sec = (total_dur / num_blocks) * (index + 1)
    return _seconds_to_srt_time(end_sec)


def _seconds_to_srt_time(seconds: float) -> str:
    """
    Convert seconds to SRT timestamp format (HH:MM:SS,mmm).

    Args:
        seconds: Time in seconds

    Returns:
        SRT timestamp string
    """
    # Handle negative or zero
    if seconds < 0:
        seconds = 0

    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)

    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

