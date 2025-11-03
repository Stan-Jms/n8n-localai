# Demo Assets

Place sample files here for smoke testing:

- `voice.mp3` - Sample voice narration (5-10 seconds)
- `music.mp3` - Background music loop
- `bg.mp4` - Background video or `bg.jpg` as image
- `subs.srt` - Sample subtitle file

These files are used by the smoke tests in `apps/worker/tests/test_render_smoke.py`.

## Getting Sample Assets

For testing purposes, you can create minimal assets:

### voice.mp3
Use OpenAI TTS or any TTS service to generate a short sample.

### music.mp3  
Use royalty-free music from:
- Pixabay
- YouTube Audio Library
- Free Music Archive

### bg.mp4
Any vertical video (1080×1920 or larger) that can be looped.

### subs.srt
Sample format:

```
1
00:00:00,000 --> 00:00:02,500
This is the first subtitle block

2
00:00:02,500 --> 00:00:05,000
This is the second subtitle block
```

## Quick Test Assets

If you just want to test the system quickly, you can use placeholder files:

```bash
# Create minimal test files
echo "test audio" > assets/demo/voice.mp3
echo "test music" > assets/demo/music.mp3  
echo "test subtitle" > assets/demo/subs.srt

# For background, use a solid color image
# (you'll need to create a simple JPG or MP4)
```

**Note**: These placeholder files won't actually work for real rendering, but they'll help test file paths and workflow execution.

