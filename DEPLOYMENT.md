# 🚀 Deployment Guide

This guide covers various deployment options for the AI Chatbot.

## 📋 Table of Contents

- [Local Development](#local-development)
- [Docker Deployment](#docker-deployment)
- [Docker Compose](#docker-compose)
- [Vercel](#vercel)
- [Heroku](#heroku)
- [Railway](#railway)
- [DigitalOcean](#digitalocean)

## 🏠 Local Development

### Prerequisites
- Python 3.11+
- Google Gemini API key

### Setup
```bash
# Clone the repository
git clone https://github.com/syed-mujtaba-stack/my-chainlit-agentic-bot.git
cd my-chainlit-agentic-bot

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -e .

# Configure environment
cp .env.example .env
# Add your GEMINI_API_KEY to .env

# Run locally
chainlit run main.py
```

## 🐳 Docker Deployment

### Build and Run
```bash
# Build the Docker image
docker build -t ai-chatbot .

# Run the container
docker run -p 8000:8000 --env-file .env ai-chatbot
```

### Docker Compose (Recommended)
```bash
# Start with Docker Compose
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Production with Nginx
```bash
# Start with nginx reverse proxy
docker-compose --profile production up -d
```

## ☁️ Cloud Deployment

### Vercel
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel --prod
```

**Environment Variables** (set in Vercel dashboard):
- `GEMINI_API_KEY`: Your Gemini API key
- `PYTHON_VERSION`: 3.12

### Heroku
```bash
# Install Heroku CLI
# Create app
heroku create your-app-name

# Set environment variables
heroku config:set GEMINI_API_KEY=your_api_key

# Deploy
git push heroku main
```

### Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

### DigitalOcean App Platform
1. Create a new app in DigitalOcean dashboard
2. Connect your GitHub repository
3. Set environment variables:
   - `GEMINI_API_KEY`: Your Gemini API key
4. Deploy with these settings:
   - Build Command: `pip install -e .`
   - Run Command: `chainlit run main.py --host 0.0.0.0 --port $PORT`
   - HTTP Port: 8000

## 🔧 Configuration

### Environment Variables
```bash
# Required
GEMINI_API_KEY=your_gemini_api_key

# Optional
HOST=0.0.0.0
PORT=8000
PYTHON_VERSION=3.12
DEBUG=false
LOG_LEVEL=INFO
```

### Production Settings
For production deployments:

1. **Use HTTPS**: Configure SSL certificates
2. **Set up reverse proxy**: Use nginx or similar
3. **Monitor logs**: Set up log aggregation
4. **Health checks**: Use `/health` endpoint
5. **Rate limiting**: Implement rate limiting
6. **Authentication**: Add user authentication

## 🏥 Health Monitoring

### Health Check Endpoint
```bash
curl https://your-domain.com/health
```

Response:
```json
{
  "status": "healthy",
  "timestamp": "2026-01-30T09:00:00",
  "service": "ai-chatbot",
  "model": "gemini-2.5-flash",
  "version": "1.0.0",
  "sessions": 5
}
```

### Monitoring Tools
- **Uptime monitoring**: UptimeRobot, Pingdom
- **Log monitoring**: Logtail, Papertrail
- **Error tracking**: Sentry
- **Performance**: New Relic, DataDog

## 🔒 Security Considerations

### API Key Security
- Never commit API keys to version control
- Use environment variables in production
- Rotate keys regularly
- Monitor API usage

### Network Security
- Use HTTPS in production
- Configure firewall rules
- Implement rate limiting
- Set up CORS policies

### Container Security
```bash
# Scan for vulnerabilities
docker scan ai-chatbot

# Use non-root user (already configured)
# Minimal base image (python:3.12-slim)
# Regular security updates
```

## 📊 Scaling

### Horizontal Scaling
- Use container orchestration (Kubernetes, Docker Swarm)
- Load balancer configuration
- Session management considerations

### Vertical Scaling
- Increase memory/CPU allocation
- Optimize model inference
- Cache frequently used responses

## 🚨 Troubleshooting

### Common Issues

**Container won't start**
```bash
# Check logs
docker logs ai-chatbot

# Common fixes:
# - Verify API key is set
# - Check port availability
# - Ensure dependencies are installed
```

**Health check failing**
```bash
# Test health endpoint
curl http://localhost:8000/health

# Check if service is running
docker ps
```

**Memory issues**
```bash
# Monitor memory usage
docker stats ai-chatbot

# Increase memory limit
docker run --memory=2g ai-chatbot
```

### Performance Optimization

1. **Reduce cold starts**: Use warm containers
2. **Optimize model loading**: Cache model instances
3. **Implement caching**: Redis for session data
4. **Load balancing**: Multiple instances behind load balancer

## 📞 Support

For deployment issues:
- Check logs: `docker-compose logs -f`
- Review this guide
- Open an issue on GitHub
- Check the troubleshooting section

---

**Happy Deploying! 🎉**
