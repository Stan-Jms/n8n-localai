# n8n-LocalAI Project

A workflow automation project combining n8n (workflow automation) with LocalAI (self-hosted LLM/ML inference).

## Overview

This project provides a self-hosted solution for:
- **n8n**: Workflow automation platform for connecting different services and APIs
- **LocalAI**: Local inference server for AI models (LLMs, embeddings, etc.)

## Features

- Self-hosted workflow automation
- Local AI model inference (no external API calls)
- Privacy-focused setup (data stays on your machine)
- Easy deployment with Docker Compose
- Customizable AI models

## Prerequisites

- Docker
- Docker Compose
- 8GB+ RAM (for AI models)
- NVIDIA GPU (optional, for faster inference)

## Quick Start

1. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd n8n-localai
   ```

2. Copy the environment template:
   ```bash
   copy .env.template .env
   ```

3. Edit `.env` and configure your settings

4. Start the services:
   ```bash
   docker compose up -d
   ```

5. Access the services:
   - n8n: http://localhost:5678
   - LocalAI API: http://localhost:8080
   - LocalAI UI: http://localhost:8081

## Configuration

### n8n Configuration

- Default credentials: user@example.com / password (change immediately!)
- Data is stored in `./n8n_data`

### LocalAI Configuration

- Default model: mistral-7b-instruct
- Models are stored in `./models`
- API follows OpenAI-compatible format

## Pre-built Workflows

This project includes ready-to-use workflows that you can import into n8n:

### 🚀 Salesforce AI Testing Workflow

**File**: `workflows/salesforce-ai-testing-workflow.json`

Automated Salesforce data validation with AI-powered quality control:

- ✅ Automatically queries Salesforce (Contacts, Leads, Opportunities, etc.)
- ✅ Validates data using LocalAI intelligence
- ✅ Detects anomalies and data quality issues
- ✅ Sends email alerts when human intervention is needed
- ✅ Optional screenshot capture for visual validation
- ✅ Scheduled or manual execution

**Quick Start:**
1. Import `workflows/salesforce-ai-testing-workflow.json` into n8n
2. Configure Salesforce OAuth2 credentials
3. Set up SMTP for email notifications
4. Activate the workflow

**Full Documentation**: See `workflows/SALESFORCE-AI-TESTING-README.md` for detailed setup instructions, configuration options, and troubleshooting.

**Configuration**: Customize the workflow using `workflows/salesforce-config-example.json` as a reference.

### 📘 Example LocalAI Chat Workflow

**File**: `workflows/example-localai-workflow.json`

Basic example showing how to integrate LocalAI with n8n:

- Receives webhook requests
- Calls LocalAI for chat completions
- Returns AI responses

## Usage Examples

### Basic Workflow

Create an n8n workflow that:
1. Receives a trigger (webhook, schedule, etc.)
2. Calls LocalAI API for text generation
3. Processes the response
4. Sends to your desired destination

### Example n8n HTTP Request Node

```json
{
  "method": "POST",
  "url": "http://localai:8080/v1/chat/completions",
  "headers": {
    "Content-Type": "application/json"
  },
  "body": {
    "model": "mistral-7b-instruct",
    "messages": [
      {
        "role": "user",
        "content": "Hello, how are you?"
      }
    ]
  }
}
```

## Directory Structure

```
n8n-localai/
├── .env.template          # Environment variables template
├── .gitignore             # Git ignore rules
├── docker-compose.yml     # Docker Compose configuration
├── models/                # Local AI models directory
├── n8n_data/              # n8n persistent data
├── README.md              # This file
└── workflows/             # Exported n8n workflows
```

## Model Management

### Downloading Models

Models are automatically downloaded on first use. To pre-download:

```bash
docker compose exec localai curl http://localhost:8080/models/apply -X POST -H "Content-Type: application/json" -d '{"id": "mistral-7b-instruct"}'
```

### Supported Models

- Mistral 7B Instruct
- Llama 2/3
- Orca
- And more via LocalAI's model library

See [LocalAI Model Library](https://github.com/go-skynet/model-gallery) for all available models.

## Troubleshooting

### Port Conflicts

If ports 5678, 8080, or 8081 are in use, edit `docker-compose.yml` and change the port mappings.

### Low Memory

If you get out-of-memory errors:
- Use smaller AI models (7B instead of 13B+)
- Increase Docker memory limit
- Use quantization (Q4/Q8) models

### GPU Support

For NVIDIA GPU support, uncomment the GPU-related lines in `docker-compose.yml` and ensure you have nvidia-docker2 installed.

## Backup

Important data directories:
- `./n8n_data` - n8n workflows and credentials
- `./models` - Downloaded AI models
- `./workflows` - Exported workflow backups

## Security Considerations

- Change default n8n credentials immediately
- Use environment variables for sensitive data
- Consider setting up reverse proxy with SSL
- Firewall rules for production deployment

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License

## Resources

- [n8n Documentation](https://docs.n8n.io)
- [LocalAI Documentation](https://localai.io)
- [n8n Forum](https://community.n8n.io)
- [LocalAI GitHub](https://github.com/mudler/LocalAI)

## Support

For issues and questions:
- n8n: [Community Forum](https://community.n8n.io)
- LocalAI: [GitHub Issues](https://github.com/mudler/LocalAI/issues)

