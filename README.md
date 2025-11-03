# Reddit TTS Video Automation

Automate the creation and publication of vertical videos (1080×1920) from Reddit stories using n8n, OpenAI APIs, and FFmpeg.

## 🎯 Overview

This project automatically:
1. Fetches top Reddit posts from specified subreddits
2. Rewrites content using OpenAI LLM for TikTok/Shorts style
3. Generates voice narration with OpenAI TTS
4. Renders professional videos with FFmpeg (background + music + subtitles)
5. Uploads to YouTube Shorts and X (Twitter)

**Budget-friendly**: Uses GPT-4o-mini and TTS-1 for minimal API costs (<€0.02 per 60s video)

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose
- OpenAI API key
- YouTube & Twitter API credentials (optional for testing)
- 4GB+ RAM

### Installation

1. **Clone and setup:**
   ```bash
   git clone <repo-url>
   cd reddit-tts-video
   cp env.example .env
   ```

2. **Configure .env:**
   ```bash
   # Required
   OPENAI_API_KEY=sk-...
   
   # Optional (leave empty for testing)
   YOUTUBE_OAUTH_CLIENT_ID=...
   TWITTER_API_KEY=...
   ```

3. **Add demo assets:**
   ```bash
   # Copy sample files (see assets/demo/)
   cp assets/demo/*.mp3 assets/music/
   cp assets/demo/*.mp4 assets/bg/
   ```

4. **Start services:**
   ```bash
   docker compose up -d
   ```

5. **Access n8n UI:**
   - Open http://localhost:5678
   - Import `workflows/reddit-tts-video-upload.json`
   - Configure credentials in n8n

6. **Test run:**
   - In n8n, click "Execute Workflow"
   - Check `/output` directory for generated video

## 📁 Project Structure

```
reddit-tts-video/
├── apps/
│   └── worker/              # FastAPI + FFmpeg service
│       ├── app/
│       │   ├── main.py      # FastAPI endpoints
│       │   ├── srt.py       # SRT generation
│       │   ├── ffmpeg.py    # FFmpeg wrappers
│       │   └── models.py    # Pydantic schemas
│       ├── tests/
│       │   └── test_render_smoke.py
│       └── Dockerfile
├── workflows/
│   └── reddit-tts-video-upload.json
├── assets/
│   ├── music/               # Background music (MP3)
│   ├── bg/                  # Background videos (MP4) or images (JPG)
│   └── demo/                # Sample files for testing
├── prompts/
│   └── rewrite.yaml         # LLM prompt template
├── output/                  # Generated videos (created at runtime)
├── docker-compose.yml
├── env.example
├── Makefile
└── README.md
```

## 🔧 Configuration

### Environment Variables

Key settings in `.env`:

```bash
# LLM & TTS
OPENAI_LLM_MODEL=gpt-4o-mini      # Rewrite text
OPENAI_TTS_MODEL=tts-1            # Generate voice
OPENAI_TTS_VOICE=alloy            # Voice: alloy, echo, fable, etc.

# Reddit
REDDIT_SUBREDDITS=AITA,relationships,TrueOffMyChest
REDDIT_MIN_SCORE=500
REDDIT_TEXT_MIN_LEN=600
REDDIT_TEXT_MAX_LEN=2500

# Render
RENDER_TARGET_SECONDS=60          # Video duration
RENDER_WIDTH=1080
RENDER_HEIGHT=1920
RENDER_FPS=30
RENDER_VIDEO_BITRATE=6M
RENDER_AUDIO_BITRATE=192k
```

### Worker Endpoints

The FastAPI worker exposes:

- `POST /srt` - Generate SRT subtitles from text blocks
- `POST /render` - Render video with FFmpeg
- `POST /probe` - Get audio duration/metadata
- `GET /health` - Health check

### Assets Requirements

**Background:**
- MP4 video loops (recommended) or JPG images
- Recommended: 1080×1920 or larger

**Music:**
- MP3 files, royalty-free
- 30-60s loops work best

**Demo assets:**
See `assets/demo/` for sample files you can use for testing.

## 🧪 Testing

### Smoke Test

Run the automated smoke test:

```bash
make test
```

This will:
1. Render a 5-10s video with demo assets
2. Verify output quality
3. Check FFmpeg pipeline

### Manual Testing

```bash
# Start services
docker compose up -d

# Test worker
curl http://localhost:8080/health

# Manual render (if assets exist)
curl -X POST http://localhost:8080/render \
  -H "Content-Type: application/json" \
  -d '{
    "voice_path": "/data/assets/demo/voice.mp3",
    "music_path": "/data/assets/demo/music.mp3",
    "bg_path": "/data/assets/demo/bg.mp4",
    "srt_path": "/data/assets/demo/subs.srt",
    "out_path": "/data/output/test.mp4",
    "target_sec": 10
  }'
```

## 📊 Cost Estimates

Per 60-second video:

- **GPT-4o-mini**: ~€0.001 (600 tokens @ $0.150/1M)
- **TTS-1**: ~€0.015 (400 chars @ $15/1M)
- **Total**: <€0.02

Monthly (1 video/day): **~€0.60**

## 🔍 Troubleshooting

### FFmpeg Errors

```bash
# Check FFmpeg in container
docker compose exec worker ffmpeg -version

# View worker logs
docker compose logs worker
```

### n8n Execution Issues

- Check credentials are configured
- Verify environment variables are loaded
- Review n8n execution logs

### Port Conflicts

Edit `docker-compose.yml` to change ports:
- n8n: 5678
- worker: 8080

### Upload Failures

YouTube/Twitter uploads fail gracefully:
- Videos are saved to `/output`
- Logs available in n8n execution history

## 🚢 Production Deployment

### Security

1. Set strong n8n password
2. Use environment secrets
3. Enable HTTPS (reverse proxy)
4. Restrict ports with firewall

### Monitoring

```bash
# View logs
docker compose logs -f n8n worker

# Check health
curl http://localhost:8080/health
```

### Scaling

- Worker: stateless, can run multiple instances
- n8n: single instance for workflow execution
- Consider Redis for caching (optional)

## 📈 Future Enhancements

- Instagram + TikTok uploads
- Multiple TTS voices per video
- Dynamic background selection (keyword-based)
- PII/NSFW detection with LLM
- Multi-language support (FR/EN)
- loudnorm EBU R128 audio normalization
- Video analytics and A/B testing

## 🧱 Tech Stack

- **n8n**: Workflow automation
- **FastAPI**: Worker service
- **FFmpeg**: Video processing
- **OpenAI**: LLM + TTS
- **Docker**: Containerization
- **Pydantic**: Data validation
- **Pytest**: Testing

## 📝 License

MIT License

## 🤝 Contributing

1. Fork the repo
2. Create feature branch
3. Make changes
4. Run tests: `make test`
5. Submit PR

## 📚 Resources

- [n8n Docs](https://docs.n8n.io)
- [FFmpeg Docs](https://ffmpeg.org/documentation.html)
- [OpenAI API](https://platform.openai.com/docs)
- [YouTube Data API](https://developers.google.com/youtube/v3)
- [Twitter API](https://developer.twitter.com)

## 🆘 Support

- Issues: GitHub Issues
- Discussions: GitHub Discussions
- n8n: [community.n8n.io](https://community.n8n.io)

---

**Built with ❤️ for creators who want to automate without the overhead.**
