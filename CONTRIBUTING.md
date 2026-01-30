# Contributing to AI Chatbot

Thank you for your interest in contributing to our AI Chatbot project! This guide will help you get started.

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Git
- Google Gemini API key

### Setup Development Environment

1. **Fork and Clone**
```bash
git clone https://github.com/your-username/my-chainlit-agentic-bot.git
cd my-chainlit-agentic-bot
```

2. **Create Virtual Environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -e .
# or with uv
uv sync
```

4. **Configure Environment**
```bash
cp .env.example .env
# Add your GEMINI_API_KEY to .env
```

5. **Run Development Server**
```bash
chainlit run main.py --watch
```

## 📝 Development Guidelines

### Code Style
- Use Python 3.11+ features
- Follow PEP 8 style guidelines
- Use type hints for all functions
- Write clear, descriptive docstrings

### Code Organization
- Keep `main.py` as the single file application (as per project requirements)
- Add new features as separate functions within `main.py`
- Use proper error handling and logging

### Testing
- Test all new features thoroughly
- Ensure existing functionality isn't broken
- Test with different Gemini API models

## 🤝 How to Contribute

### Reporting Issues
1. Check existing issues first
2. Use the provided issue templates
3. Include detailed steps to reproduce
4. Provide environment details

### Submitting Changes
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Test thoroughly
5. Commit with descriptive messages
6. Push to your fork
7. Create a pull request

### Feature Ideas
- **Enhanced UI**: Add more interactive elements
- **Model Switching**: Allow users to switch between Gemini models
- **Conversation Export**: Add PDF/Markdown export options
- **Voice Input/Output**: Integrate speech-to-text and text-to-speech
- **File Upload**: Allow users to upload files for analysis
- **Custom Prompts**: Add prompt templates and customization
- **Analytics**: Track usage patterns and popular topics
- **Multi-language**: Add support for different languages

## 🛠️ Development Tools

### Recommended VS Code Extensions
- Python
- Pylance
- Black Formatter
- GitLens

### Useful Commands
```bash
# Format code
black main.py

# Sort imports
isort main.py

# Lint code
flake8 main.py

# Run tests
pytest

# Check dependencies
pip list
```

## 📋 Pull Request Process

1. **Update Documentation**: If your changes affect functionality, update the README
2. **Test Changes**: Ensure everything works as expected
3. **Update Changelog**: Add your changes to the changelog
4. **Submit PR**: Use the provided PR template

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Special contributor badges

## 📞 Get Help

- **Issues**: For bug reports and feature requests
- **Discussions**: For general questions and ideas
- **Email**: For private matters

## 📄 License

By contributing, you agree that your contributions will be licensed under the same license as the project.

---

Happy coding! 🎉
