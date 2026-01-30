# 🤖 AI Chatbot - Powered by Gemini

A powerful AI chatbot built with Google's Gemini API and Chainlit UI, featuring advanced conversation management and real-time responses.

## ✨ Features

- **🧠 Advanced AI**: Powered by Google Gemini 1.5 Flash model
- **💬 Smart Conversations**: Context-aware chat with message history
- **⚡ Real-time Responses**: Fast async message processing
- **🛡️ Safety First**: Built-in content filtering and safety controls
- **📊 Session Management**: Track conversation statistics and export history
- **🎨 Beautiful UI**: Modern Chainlit interface with markdown support
- **🔧 Custom Commands**: Special commands for enhanced functionality

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Google Gemini API key

### Installation

1. **Clone and setup:**
```bash
git clone <your-repo>
cd agentic-bot
```

2. **Install dependencies:**
```bash
pip install -e .
# or with uv
uv sync
```

3. **Configure environment:**
```bash
# Create .env file with your Gemini API key
echo "GEMINI_API_KEY=your_gemini_api_key_here" > .env
```

4. **Run the chatbot:**
```bash
chainlit run main.py
```

5. **Open your browser:**
Navigate to `http://localhost:8000`

## 🎮 Usage

### Basic Chat
Simply start typing your questions or requests. The AI will respond with helpful, context-aware answers.

### Special Commands
- `/help` - Show all available commands and features
- `/clear` - Clear conversation history
- `/stats` - Display session statistics
- `/export` - Export conversation history as JSON

### Capabilities
The AI assistant can help with:
- 💻 **Coding & Development**: Write code, debug issues, explain concepts
- 📊 **Data Analysis**: Analyze data, create insights, visualize information
- 📝 **Content Creation**: Write articles, stories, marketing copy
- 🔍 **Research**: Find information, summarize topics, explain concepts
- 🎨 **Creative Tasks**: Brainstorm ideas, creative writing, design suggestions
- 📚 **Learning**: Explain complex topics, provide tutorials, answer questions

## 🏗️ Architecture

### Core Components

**ChatMessage**: Data structure for storing conversation messages with metadata
**ChatSession**: Manages individual user sessions with Gemini model
**AIChatbot**: Main orchestrator handling multiple sessions and message processing

### Key Features

- **Session Management**: Each user gets a dedicated session with conversation history
- **Safety Controls**: Configurable content filtering and harm prevention
- **Async Processing**: Non-blocking message handling for better performance
- **Export Functionality**: Save conversations for later reference
- **Statistics Tracking**: Monitor usage patterns and session metrics

## 🔧 Configuration

### Model Settings
The chatbot uses Gemini 1.5 Flash with these default settings:
- Temperature: 0.7 (balanced creativity)
- Top-p: 0.9 (nucleus sampling)
- Top-k: 40 (token diversity)
- Max tokens: 2048 (response length)

### Safety Settings
Built-in safety filters for:
- Harassment
- Hate speech  
- Sexually explicit content
- Dangerous content

## 📝 Development

### Project Structure
```
agentic-bot/
├── main.py              # Main application file
├── .env                 # Environment variables
├── pyproject.toml       # Dependencies and config
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

### Key Dependencies
- `chainlit>=2.9.6` - UI framework
- `google-generativeai>=0.3.0` - Gemini API client
- `python-dotenv>=0.9.9` - Environment management
- `fastapi>=0.128.0` - Web framework (for future extensions)

## 🚀 Deployment

### Local Development
```bash
chainlit run main.py --host 0.0.0.0 --port 8000
```

### Production Deployment
For production, consider:
1. Using a reverse proxy (nginx)
2. Setting up SSL certificates
3. Configuring environment variables properly
4. Adding rate limiting and authentication

## 🔒 Security Notes

- Keep your Gemini API key secure and never commit it to version control
- The chatbot includes safety filters but monitor usage for abuse
- Consider adding authentication for production deployments
- Regularly update dependencies for security patches

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Troubleshooting

### Common Issues

**API Key Error**: Make sure your `.env` file contains a valid Gemini API key
**Import Errors**: Run `pip install -e .` to install dependencies
**Port Already in Use**: Change the port using `--port 8001` or kill the existing process

### Getting Help
- Check the [Chainlit documentation](https://docs.chainlit.io/)
- Review [Google Gemini API docs](https://ai.google.dev/docs)
- Open an issue in the repository

---

**Built with ❤️ using Google Gemini and Chainlit**