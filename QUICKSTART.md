# 🚀 Quick Start - Reddit TTS Video Automation

Get your first automated video in 5 minutes!

## ⚡ Fast Track

```bash
# 1. Configure
cp env.example .env
# Edit .env and add OPENAI_API_KEY

# 2. Start
docker compose up -d

# 3. Access
# Open http://localhost:5678

# 4. Import workflow
# Upload workflows/reddit-tts-video-upload.json

# 5. Configure OpenAI credentials in n8n

# 6. Execute workflow (manual test)

# 7. Check output/
ls output/
```

## 📋 What You Need

- **Docker** installed
- **OpenAI API key** (get at platform.openai.com)
- 5-10 minutes
- Optional: YouTube/Twitter for uploads

## 🎬 What Happens

1. **Reddit** → Fetches top posts from r/AITA, relationships, etc.
2. **LLM** → Rewrites content for TikTok/Shorts style  
3. **TTS** → Generates voice narration
4. **FFmpeg** → Renders video with music + subtitles
5. **Upload** → Posts to YouTube Shorts + X (optional)

**Result**: Vertical video (1080×1920) ready to publish!

## 💰 Cost

- **Per video**: <€0.02
- **Monthly** (1/day): ~€0.60
- Uses GPT-4o-mini + TTS-1 (budget-friendly)

## 🎯 First Video

1. **Start services**
   ```bash
   docker compose up -d
   ```

2. **Open n8n**
   - http://localhost:5678
   - Import workflow
   - Configure OpenAI credentials

3. **Manual test**
   - Click "Execute Workflow"
   - Wait ~60 seconds
   - Check `output/out_1080x1920.mp4`

4. **Enable automation**
   - Activate workflow
   - Set schedule (daily 9 AM)

## 🔧 Configuration

Edit `.env`:

```bash
# Required
OPENAI_API_KEY=sk-...

# Reddit (customize subreddits)
REDDIT_SUBREDDITS=AITA,relationships,TrueOffMyChest
REDDIT_MIN_SCORE=500

# Render settings
RENDER_TARGET_SECONDS=60
```

## 🆘 Troubleshooting

**Workers won't start?**
```bash
docker compose logs
```

**No output video?**
- Check Reddit API isn't blocked
- Verify assets exist (music, bg)
- Review n8n execution logs

**FFmpeg errors?**
```bash
docker compose exec worker ffmpeg -version
```

## 📚 More Info

- **Full Docs**: README.md
- **Setup Guide**: SETUP.md
- **Architecture**: CURSOR_TASK.md
- **Makefile**: Quick commands available

## ✅ Success Criteria

Your system is working when:
- ✅ n8n accessible at localhost:5678
- ✅ Worker responds to /health
- ✅ Workflow executes without errors
- ✅ MP4 file created in output/
- ✅ Video plays and has subtitles

## 🎉 Next Steps

1. Add your music/background assets
2. Customize subreddits
3. Adjust LLM prompts
4. Configure upload destinations
5. Set up monitoring
6. Go live!

---

**Questions?** Check README.md or project docs.

**Ready to automate?** Run `make up` and get started!
