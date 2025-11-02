# Contributing to n8n-LocalAI

Thank you for your interest in contributing to this project! This document provides guidelines and instructions for contributing.

## Getting Started

1. Fork the repository (if hosted remotely)
2. Clone your fork: `git clone <your-fork-url>`
3. Create a new branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Commit your changes: `git commit -m "Add feature X"`
6. Push to your fork: `git push origin feature/your-feature-name`
7. Create a Pull Request

## Development Setup

### Prerequisites

- Docker and Docker Compose
- Git
- Basic knowledge of n8n workflows
- Familiarity with LocalAI or AI APIs

### Setting Up Development Environment

```bash
# Clone the repository
git clone <repo-url>
cd n8n-localai

# Copy environment template
copy .env.template .env

# Edit .env with your settings
notepad .env

# Start development environment
docker compose up -d
```

## Contribution Guidelines

### Code Style

- Use clear, descriptive names for variables and functions
- Add comments for complex logic
- Follow existing code patterns
- Keep functions focused and single-purpose

### Commit Messages

Follow these conventions:

- Use present tense: "Add feature" not "Added feature"
- Use imperative mood: "Fix bug" not "Fixes bug"
- First line should be < 50 characters
- Add detailed description after blank line if needed

Good examples:
```
Add support for Llama 2 models
Fix memory leak in LocalAI container
Update documentation for GPU setup
```

### Pull Request Process

1. **Update Documentation**: If you add features, update relevant docs
2. **Add Tests**: Include tests for new functionality if applicable
3. **Test Locally**: Ensure `docker compose up` works with your changes
4. **Update CHANGELOG**: Add entry describing your changes
5. **Request Review**: Tag maintainers for review

### Documentation Contributions

Documentation is just as important as code! Areas that always need improvement:

- Workflow examples
- Troubleshooting guides
- Performance optimization tips
- Integration examples with other tools

### Workflow Contributions

If you create useful n8n workflows, please share:

1. Create a workflow JSON file
2. Add documentation explaining its purpose
3. Include example inputs/outputs
4. Add to workflows/ directory

## Areas for Contribution

### High Priority

- Additional workflow examples
- Performance optimization guides
- GPU setup documentation
- Multi-model support examples
- Integration with other AI services

### Medium Priority

- Monitoring and alerting setup
- Backup/restore procedures
- CI/CD pipeline configuration
- Testing frameworks
- Security hardening guides

### Nice to Have

- Helm charts for Kubernetes
- Terraform modules
- Ansible playbooks
- Prometheus exporters
- Grafana dashboards

## Testing

Before submitting a PR:

```bash
# Test Docker Compose configuration
docker compose config

# Start services
docker compose up -d

# Check logs for errors
docker compose logs

# Verify endpoints
curl http://localhost:8080/healthz
curl http://localhost:5678/healthz

# Clean up
docker compose down
```

## Reporting Issues

When reporting issues, include:

1. **OS and Docker version**: `docker --version`
2. **Steps to reproduce**: Clear reproduction steps
3. **Expected behavior**: What should happen
4. **Actual behavior**: What actually happens
5. **Logs**: Relevant Docker logs
6. **Environment**: `.env` settings (sanitize secrets!)

## Security

**DO NOT**:
- Commit `.env` files
- Include API keys or passwords
- Share credentials in issues or PRs
- Push sensitive data to any branch

**DO**:
- Use `.env.template` for examples
- Redact secrets in screenshots
- Report security issues privately
- Follow responsible disclosure

## Community Guidelines

- Be respectful and inclusive
- Provide constructive feedback
- Help others when possible
- Follow the code of conduct (if established)
- Celebrate others' contributions

## Questions?

- Open an issue for bugs or feature requests
- Start a discussion for general questions
- Contact maintainers for sensitive matters

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for helping improve n8n-LocalAI! 🚀

