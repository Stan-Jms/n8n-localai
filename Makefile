.PHONY: help dev build up down restart logs test clean install

# Default target
help:
	@echo "Reddit TTS Video Automation - Commands"
	@echo ""
	@echo "Setup:"
	@echo "  make install    - Setup environment and dependencies"
	@echo "  make build      - Build Docker images"
	@echo ""
	@echo "Development:"
	@echo "  make dev        - Start development services"
	@echo "  make up         - Start production services"
	@echo "  make down       - Stop all services"
	@echo "  make restart    - Restart all services"
	@echo ""
	@echo "Debugging:"
	@echo "  make logs       - Show all logs"
	@echo "  make logs-n8n   - Show n8n logs"
	@echo "  make logs-worker- Show worker logs"
	@echo ""
	@echo "Testing:"
	@echo "  make test       - Run smoke tests"
	@echo "  make test-unit  - Run unit tests only"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean      - Clean output and temp files"

# Install dependencies and setup
install:
	@echo "Setting up project..."
	@if [ ! -f .env ]; then cp env.example .env && echo "Created .env file"; fi
	@docker compose build
	@echo "Setup complete! Edit .env and run 'make up'"

# Build Docker images
build:
	docker compose build --no-cache

# Start development
dev: up
	@echo "Development environment ready!"
	@echo "n8n: http://localhost:5678"
	@echo "Worker: http://localhost:8080"

# Start production
up:
	docker compose up -d
	@echo "Services starting..."
	@sleep 5
	@docker compose ps

# Stop services
down:
	docker compose down

# Restart services
restart: down up

# Show logs
logs:
	docker compose logs -f

logs-n8n:
	docker compose logs -f n8n

logs-worker:
	docker compose logs -f worker

# Run tests
test:
	@echo "Running smoke tests..."
	docker compose exec worker pytest apps/worker/tests/test_render_smoke.py -v

test-unit:
	@echo "Running unit tests..."
	docker compose exec worker pytest apps/worker/tests/ -v -k "not integration"

# Cleanup
clean:
	@echo "Cleaning up..."
	rm -rf output/*
	docker compose down -v
	@echo "Cleanup complete!"

# Check health
health:
	@echo "Checking services..."
	@curl -s http://localhost:8080/health || echo "Worker not responding"
	@curl -s http://localhost:5678/healthz || echo "n8n not responding"

# Setup output directory
setup:
	mkdir -p output
	mkdir -p assets/music assets/bg assets/demo
	@echo "Directories created"

# Quick start (all in one)
quick: setup install up
	@echo ""
	@echo "✅ Quick start complete!"
	@echo ""
	@echo "Next steps:"
	@echo "1. Edit .env with your API keys"
	@echo "2. Visit http://localhost:5678"
	@echo "3. Import workflows/reddit-tts-video-upload.json"
	@echo "4. Execute workflow manually"

