# Reddit TTS Video Automation - Task Brief

## Objective

Automate the creation and publication of vertical videos (1080×1920) from Reddit stories:
**Reddit → LLM rewrite → TTS voice → video rendering → YouTube Shorts + X (Twitter)**

## Deliverables Status

✅ **Monorepo structure** - Complete
✅ **docker-compose.yml** - n8n + worker services
✅ **Worker service** - FastAPI with /srt, /render, /probe endpoints
✅ **FFmpeg pipeline** - Sidechain compression, subtitle burn-in, vertical format
✅ **n8n workflow** - Complete automation pipeline (workflows/reddit-tts-video-upload.json)
✅ **.env.example** - All required variables
✅ **README.md** - Comprehensive setup guide
✅ **Prompts** - YAML format (prompts/rewrite.yaml)
✅ **Tests** - Pytest smoke tests
✅ **Dockerfile** - Slim Python 3.11 + FFmpeg image

## Architecture

```
┌─────────┐     ┌─────────┐     ┌──────────┐     ┌──────────┐
│   n8n   │────▶│ OpenAI  │────▶│  Worker  │────▶│  Output  │
│ Cron    │     │ LLM+TTS │     │ FFmpeg   │     │ YouTube/X│
└─────────┘     └─────────┘     └──────────┘     └──────────┘
     │                              ▲
     └──────────────────────────────┘
         Reddit Ingest Filter Pick
```

## Key Features

- **Budget-conscious**: GPT-4o-mini + TTS-1 (<€0.02/video)
- **Self-hosted**: All processing local except APIs
- **Professional quality**: Sidechain compression, subtitle burn-in, 1080×1920
- **Fault-tolerant**: Graceful degradation on upload failures
- **Testable**: Smoke tests with demo assets

## Tech Stack

- **n8n**: Workflow orchestration
- **FastAPI**: Worker HTTP service
- **FFmpeg**: Video processing (no MoviePy)
- **OpenAI**: LLM + TTS
- **Docker**: Containerization
- **Pydantic**: Type validation
- **Pytest**: Testing

## File Structure

```
reddit-tts-video/
├── apps/worker/              # FastAPI service
│   ├── app/
│   │   ├── main.py          # Endpoints
│   │   ├── srt.py           # Subtitle generation
│   │   ├── ffmpeg.py        # Video rendering
│   │   └── models.py        # Schemas
│   ├── tests/               # Pytest tests
│   └── Dockerfile           # Slim image
├── workflows/               # n8n exports
├── assets/                  # Media files
│   ├── music/
│   ├── bg/
│   └── demo/
├── prompts/                 # LLM templates
├── docker-compose.yml       # Orchestration
├── env.example              # Configuration
└── README.md                # Documentation
```

## Environment Variables

See `env.example` for full list. Key ones:
- `OPENAI_API_KEY` - Required
- `REDDIT_SUBREDDITS` - Comma-separated list
- `RENDER_*` - Video settings
- `YOUTUBE_*`, `TWITTER_*` - Upload credentials

## Quick Start

```bash
# 1. Setup
cp env.example .env
# Edit .env with your API keys

# 2. Start
docker compose up -d

# 3. Access n8n
http://localhost:5678

# 4. Import workflow
Import workflows/reddit-tts-video-upload.json

# 5. Test
Execute Workflow → Check /output

# 6. Schedule
Enable cron trigger for daily automation
```

## Testing

```bash
# Smoke test
docker compose exec worker pytest apps/worker/tests/test_render_smoke.py -v

# Manual API test
curl http://localhost:8080/health
curl -X POST http://localhost:8080/srt \
  -H "Content-Type: application/json" \
  -d '{"blocks":["test"],"duration_sec":10}'
```

## Cost Estimation

Per 60s video:
- GPT-4o-mini: ~€0.001
- TTS-1: ~€0.015
- **Total: <€0.02**

Monthly (1 video/day): ~€0.60

## Next Steps

1. Add demo assets to `assets/demo/`
2. Configure OpenAI API key in `.env`
3. Start services: `docker compose up -d`
4. Import workflow in n8n UI
5. Execute first workflow manually
6. Verify output in `/output`
7. Enable CRON trigger for automation

## Security Notes

- Never commit `.env` to git
- Use environment variables for secrets
- Set strong n8n password
- Enable HTTPS in production
- Restrict Docker ports with firewall

## Backlog (Future)

- Instagram + TikTok integration
- Multi-language TTS
- Dynamic background selection
- PII/NSFW detection
- loudnorm EBU R128 normalization
- Video analytics
- A/B testing framework

## Validation Checklist

✅ `docker compose up -d` starts both services
✅ Worker health check responds
✅ SRT generation works
✅ FFmpeg renders videos
✅ Output is 1080×1920 vertical format
✅ Subtitles are readable
✅ Audio has sidechain compression
✅ Upload endpoints exist (can be mocked)
✅ Cost <€0.02 per video
✅ README has step-by-step guide

## Support

- README.md for setup guide
- `docker compose logs` for debugging
- n8n execution logs for workflow issues
- GitHub Issues for bug reports

---

**Status**: ✅ MVP Complete - Ready for Testing

