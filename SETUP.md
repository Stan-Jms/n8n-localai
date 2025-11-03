# Quick Setup Guide

## Prerequisites

- Docker & Docker Compose installed
- OpenAI API key
- (Optional) YouTube & Twitter credentials for uploads

## Setup Steps

### 1. Environment Configuration

```bash
cp env.example .env
```

Edit `.env` with your API keys:
```bash
OPENAI_API_KEY=sk-your-key-here
```

### 2. Start Services

```bash
docker compose up -d
```

Wait for services to start (~15 seconds):
- n8n: http://localhost:5678
- worker: http://localhost:8080

### 3. Import Workflow in n8n

1. Open http://localhost:5678
2. Click "Workflows" → "Import from File"
3. Select `workflows/reddit-tts-video-upload.json`
4. Click "Import"

### 4. Configure n8n Credentials

In the n8n UI, configure these credentials:

**OpenAI (for LLM + TTS):**
- Type: OpenAI
- API Key: Your OpenAI key

**Worker (internal, no config needed):**
- Uses HTTP requests internally

**YouTube (optional):**
- Type: YouTube OAuth2
- Follow YouTube setup instructions

**Twitter (optional):**
- Type: Twitter OAuth1
- Follow Twitter setup instructions

### 5. Add Demo Assets

For testing, add sample files:

```bash
# Download or create sample files
# See assets/demo/README.md for details

assets/music/track1.mp3  # Background music
assets/bg/loop1.mp4      # Background video
```

### 6. Test Run

1. In n8n, open the workflow
2. Click "Execute Workflow"
3. Watch the execution log
4. Check `/output` for generated video

Expected: `out_1080x1920.mp4` in `output/` directory

### 7. Schedule Automation

To enable daily automation:
1. Open the workflow
2. Enable the "Daily Schedule" trigger
3. Save workflow
4. Activate workflow

## Troubleshooting

### Services Won't Start

```bash
docker compose logs worker
docker compose logs n8n
```

### Worker Health Check

```bash
curl http://localhost:8080/health
```

Should return: `{"status":"ok","service":"reddit-tts-worker"}`

### FFmpeg Issues

```bash
docker compose exec worker ffmpeg -version
```

### Missing Assets

Ensure files exist:
- `/data/assets/music/track1.mp3`
- `/data/assets/bg/loop1.mp4`

### Workflow Execution Errors

Check n8n execution logs in the UI. Common issues:
- Missing API credentials
- File paths incorrect
- Reddit API rate limits

## Next Steps

- Customize subreddits in `.env`
- Add more music/background assets
- Configure upload destinations
- Review generated videos
- Adjust prompt in `prompts/rewrite.yaml`

## Cost Monitoring

Track OpenAI API usage:
- Dashboard: https://platform.openai.com/usage
- Expected: <€0.02 per video

## Production Tips

1. Set strong n8n password
2. Use HTTPS reverse proxy
3. Set up monitoring/logging
4. Configure backup strategy
5. Review copyright on Reddit content

## Support

- Check README.md for detailed docs
- Review CURSOR_TASK.md for architecture
- n8n logs: `docker compose logs n8n`
- Worker logs: `docker compose logs worker`

