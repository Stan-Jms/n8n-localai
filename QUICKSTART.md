# Quick Start Guide

Get your n8n-LocalAI environment up and running in 5 minutes!

## Prerequisites

- Docker Desktop installed and running
- At least 8GB RAM available
- 10GB+ free disk space

## Installation Steps

### 1. Navigate to Project Directory

```bash
cd C:\Users\jamai\n8n-localai
```

### 2. Set Up Environment Variables

```powershell
# Copy the template
copy .env.template .env

# Edit .env with your preferred editor
notepad .env
```

**IMPORTANT**: Change at minimum:
- `N8N_USER` - your desired username
- `N8N_PASSWORD` - a strong password

### 3. Create Required Directories

```powershell
mkdir n8n_data
mkdir models
mkdir workflows
mkdir localai_config
```

### 4. Start the Services

```bash
docker compose up -d
```

This will:
- Download the n8n and LocalAI images (first run only)
- Create a bridge network for service communication
- Start both services in detached mode

### 5. Check Service Status

```bash
docker compose ps
```

You should see both `n8n` and `localai` containers running.

### 6. Access the Services

Open your browser:

- **n8n**: http://localhost:5678
  - Log in with credentials from `.env`
  
- **LocalAI**: http://localhost:8080
  - API documentation available

## First Steps

### Configure n8n

1. Log into n8n at http://localhost:5678
2. Complete the initial setup wizard
3. Create your first workflow

### Download an AI Model

```bash
# SSH into LocalAI container
docker compose exec localai bash

# Download a model (example: mistral-7b-instruct)
curl http://localhost:8080/models/apply -X POST -H "Content-Type: application/json" -d '{"id": "mistral-7b-instruct"}'

# Exit container
exit
```

### Test LocalAI

```bash
curl http://localhost:8080/v1/models
```

You should see a list of available models.

### Create Your First n8n + LocalAI Workflow

1. In n8n, create a new workflow
2. Add a "Webhook" node (or any trigger)
3. Add an "HTTP Request" node
4. Configure it:
   - Method: POST
   - URL: http://localai:8080/v1/chat/completions
   - Authentication: None
   - Body: JSON
   - JSON body:
     ```json
     {
       "model": "mistral-7b-instruct",
       "messages": [
         {
           "role": "user",
           "content": "{{ $json.message }}"
         }
       ]
     }
     ```
5. Add another node to process the response
6. Save and activate the workflow

## Verification

### Check Logs

```bash
# n8n logs
docker compose logs n8n

# LocalAI logs
docker compose logs localai

# Follow logs in real-time
docker compose logs -f
```

### Test API Endpoints

**LocalAI Health Check:**
```bash
curl http://localhost:8080/healthz
```

**LocalAI Chat Completion:**
```bash
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral-7b-instruct",
    "messages": [
      {"role": "user", "content": "Hello, how are you?"}
    ]
  }'
```

## Stopping the Services

```bash
# Stop services
docker compose down

# Stop and remove volumes (CAUTION: deletes data!)
docker compose down -v
```

## Common Issues

### Port Already in Use

If ports 5678, 8080, or 8081 are occupied:

1. Edit `docker-compose.yml`
2. Change the port mappings:
   ```yaml
   ports:
     - "5679:5678"  # Changed from 5678:5678
   ```
3. Restart: `docker compose down && docker compose up -d`

### Out of Memory

1. Use a smaller model (7B instead of 13B+)
2. Reduce `LOCALAI_CONTEXT_SIZE` in `.env`
3. Increase Docker Desktop memory limit

### Model Download Fails

1. Check internet connection
2. Ensure sufficient disk space
3. Try downloading directly:
   ```bash
   docker compose exec localai bash
   curl https://example.com/model.gguf -o /models/model.gguf
   ```

### n8n Can't Connect to LocalAI

Make sure both services are on the same Docker network:
```bash
docker network inspect n8n-localai-network
```

Both `n8n` and `localai` should be listed.

## Next Steps

- Read the full [README.md](README.md)
- Explore n8n community workflows
- Check out [LocalAI documentation](https://localai.io)
- Join the [n8n community forum](https://community.n8n.io)

## Getting Help

- n8n: [Community Forum](https://community.n8n.io)
- LocalAI: [GitHub Issues](https://github.com/mudler/LocalAI/issues)
- Docker: [Docker Desktop Documentation](https://docs.docker.com/desktop/)

## Useful Commands

```bash
# Restart services
docker compose restart

# Rebuild after changes
docker compose up -d --build

# View resource usage
docker stats

# Clean up unused images
docker image prune -a

# View disk usage
docker system df
```

Enjoy automating with n8n and LocalAI! 🚀

