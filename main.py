import os
import asyncio
import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime
import chainlit as cl
from dotenv import load_dotenv
import google.generativeai as genai
from google.generativeai.types import HarmCategory, HarmBlockThreshold
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import uvicorn

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Get available models and choose the best one
def get_available_model():
    """Get the best available Gemini model"""
    try:
        models = list(genai.list_models())
        print(f"Available models: {[m.name for m in models]}")
        
        preferred_models = [
            "gemini-2.5-flash",
            "gemini-2.0-flash",
            "gemini-pro-latest",
            "gemini-flash-latest",
            "gemini-1.5-pro",
            "gemini-1.5-flash"
        ]
        
        for model in preferred_models:
            for available_model in models:
                if model in available_model.name and 'generateContent' in available_model.supported_generation_methods:
                    print(f"Found matching model: {model}")
                    return model
        
        # Fallback to first available model with generateContent
        for available_model in models:
            if 'generateContent' in available_model.supported_generation_methods:
                model_name = available_model.name.split('/')[-1]
                print(f"Using fallback model: {model_name}")
                return model_name
        
        return "gemini-pro"  # Ultimate fallback
    except Exception as e:
        print(f"Error listing models: {e}")
        return "gemini-pro"

# Get the best available model
AVAILABLE_MODEL = get_available_model()
print(f"Using Gemini model: {AVAILABLE_MODEL}")

@dataclass
class ChatMessage:
    role: str
    content: str
    timestamp: datetime
    metadata: Optional[Dict[str, Any]] = None

class ChatSession:
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.messages: List[ChatMessage] = []
        self.model = genai.GenerativeModel(
            model_name=AVAILABLE_MODEL,
            safety_settings={
                HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
            },
            generation_config=genai.types.GenerationConfig(
                temperature=0.7,
                top_p=0.9,
                top_k=40,
                max_output_tokens=2048,
            )
        )
        self.chat = self.model.start_chat(history=[])
        
    def add_message(self, role: str, content: str, metadata: Optional[Dict[str, Any]] = None):
        message = ChatMessage(
            role=role,
            content=content,
            timestamp=datetime.now(),
            metadata=metadata
        )
        self.messages.append(message)
        return message
    
    def get_context_messages(self, limit: int = 10) -> List[ChatMessage]:
        """Get recent messages for context"""
        return self.messages[-limit:] if len(self.messages) > limit else self.messages
    
    async def generate_response(self, user_input: str) -> str:
        """Generate AI response using Gemini"""
        try:
            response = await self.chat.send_message_async(user_input)
            return response.text
        except Exception as e:
            return f"Error generating response: {str(e)}"

class AIChatbot:
    def __init__(self):
        self.sessions: Dict[str, ChatSession] = {}
        self.system_prompt = """You are a powerful AI assistant with the following capabilities:

🧠 **Core Abilities:**
- Advanced reasoning and problem-solving
- Creative writing and content generation
- Code generation and debugging
- Data analysis and interpretation
- Research and information synthesis

🎯 **Interaction Style:**
- Clear, concise, and helpful responses
- Ask clarifying questions when needed
- Provide structured, well-organized answers
- Use markdown formatting for readability
- Include code examples when relevant

⚡ **Special Features:**
- Real-time information processing
- Multi-step reasoning
- Context-aware conversations
- Adaptive communication style

🔒 **Guidelines:**
- Be accurate and honest
- Acknowledge limitations
- Maintain professional yet friendly tone
- Prioritize user safety and privacy

You are here to help users solve problems, learn new concepts, and accomplish tasks efficiently. Be proactive, insightful, and always aim to provide value beyond the obvious answer."""
    
    def get_or_create_session(self, session_id: str) -> ChatSession:
        """Get existing session or create new one"""
        if session_id not in self.sessions:
            self.sessions[session_id] = ChatSession(session_id)
            # Initialize with system prompt
            self.sessions[session_id].add_message("system", self.system_prompt)
        return self.sessions[session_id]
    
    async def process_message(self, session_id: str, user_input: str) -> Dict[str, Any]:
        """Process user message and generate response"""
        session = self.get_or_create_session(session_id)
        
        # Add user message
        user_msg = session.add_message("user", user_input)
        
        # Generate response
        response = await session.generate_response(user_input)
        
        # Add assistant message
        assistant_msg = session.add_message("assistant", response)
        
        return {
            "user_message": user_msg,
            "assistant_message": assistant_msg,
            "session_id": session_id,
            "total_messages": len(session.messages)
        }

# Global chatbot instance
chatbot = AIChatbot()

# FastAPI app for health checks
app = FastAPI(title="AI Chatbot Health", version="1.0.0")

@app.get("/health")
async def health_check():
    """Health check endpoint for Docker and monitoring"""
    return JSONResponse(
        status_code=200,
        content={
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "service": "ai-chatbot",
            "model": AVAILABLE_MODEL,
            "version": "1.0.0",
            "sessions": len(chatbot.sessions)
        }
    )

@app.get("/")
async def root():
    """Root endpoint"""
    return JSONResponse(
        status_code=200,
        content={
            "message": "AI Chatbot is running!",
            "health": "/health",
            "chat": "/chat",
            "docs": "/docs"
        }
    )

@cl.on_chat_start
async def on_chat_start():
    """Initialize chat session when user starts"""
    session_id = cl.user_session.get("id", "default")
    session = chatbot.get_or_create_session(session_id)
    
    await cl.Message(
        content="🚀 **AI Chatbot Initialized**\n\nHello! I'm your advanced AI assistant powered by Google's Gemini model. I can help you with:\n\n💻 **Coding & Development**\n📊 **Data Analysis**\n📝 **Content Creation**\n🔍 **Research & Learning**\n🎨 **Creative Tasks**\n\nWhat would you like to work on today?",
        author="AI Assistant"
    ).send()

@cl.on_message
async def on_message(message: cl.Message):
    """Handle incoming messages"""
    session_id = cl.user_session.get("id", "default")
    user_input = message.content
    
    # Show typing indicator
    await cl.Message(content="🤔 Thinking...", author="System").send()
    
    # Process message
    result = await chatbot.process_message(session_id, user_input)
    
    # Send response
    await cl.Message(
        content=result["assistant_message"].content,
        author="AI Assistant"
    ).send()

@cl.on_chat_end
async def on_chat_end():
    """Clean up when chat ends"""
    session_id = cl.user_session.get("id", "default")
    if session_id in chatbot.sessions:
        del chatbot.sessions[session_id]

@cl.on_settings_update
async def setup_agent(settings: dict):
    """Handle settings updates"""
    session_id = cl.user_session.get("id", "default")
    session = chatbot.get_or_create_session(session_id)
    
    # Update model configuration if settings changed
    if "temperature" in settings:
        session.model._generation_config.temperature = settings["temperature"]
    
    await cl.Message(
        content=f"✅ Settings updated: {settings}",
        author="System"
    ).send()

# Additional utility functions
def get_session_stats(session_id: str) -> Dict[str, Any]:
    """Get session statistics"""
    session = chatbot.get_or_create_session(session_id)
    return {
        "session_id": session_id,
        "total_messages": len(session.messages),
        "session_duration": (datetime.now() - session.messages[0].timestamp).total_seconds() if session.messages else 0,
        "last_activity": session.messages[-1].timestamp if session.messages else None
    }

def export_session(session_id: str) -> str:
    """Export session history as JSON"""
    session = chatbot.get_or_create_session(session_id)
    export_data = {
        "session_id": session_id,
        "exported_at": datetime.now().isoformat(),
        "messages": [
            {
                "role": msg.role,
                "content": msg.content,
                "timestamp": msg.timestamp.isoformat(),
                "metadata": msg.metadata
            }
            for msg in session.messages
        ]
    }
    return json.dumps(export_data, indent=2)

# Command handlers for advanced features
@cl.on_chat_start
async def register_commands():
    """Register custom commands"""
    commands = [
        {
            "name": "/help",
            "description": "Show available commands and features"
        },
        {
            "name": "/clear",
            "description": "Clear conversation history"
        },
        {
            "name": "/stats",
            "description": "Show session statistics"
        },
        {
            "name": "/export",
            "description": "Export conversation history"
        }
    ]
    
    for cmd in commands:
        cl.user_session.set(cmd["name"], cmd["description"])

async def handle_command(command: str, session_id: str) -> Optional[str]:
    """Handle special commands"""
    if command == "/help":
        return """🤖 **Available Commands:**

/help - Show this help message
/clear - Clear conversation history  
/stats - Show session statistics
/export - Export conversation history

💡 **Tips:**
- Ask me anything! I can help with coding, writing, analysis, and more.
- I remember our conversation context for better responses.
- Use markdown formatting in your questions for better results."""
    
    elif command == "/clear":
        session = chatbot.get_or_create_session(session_id)
        session.messages = []
        session.chat = session.model.start_chat(history=[])
        return "🧹 Conversation history cleared!"
    
    elif command == "/stats":
        stats = get_session_stats(session_id)
        return f"""📊 **Session Statistics:**

Session ID: {stats['session_id']}
Total Messages: {stats['total_messages']}
Session Duration: {stats['session_duration']:.1f} seconds
Last Activity: {stats['last_activity'].strftime('%H:%M:%S') if stats['last_activity'] else 'N/A'}"""
    
    elif command == "/export":
        export_data = export_session(session_id)
        return f"📤 **Export Ready:**\n\n```json\n{export_data}\n```"
    
    return None

# Enhanced message handler with command support
@cl.on_message
async def enhanced_on_message(message: cl.Message):
    """Enhanced message handler with command support"""
    session_id = cl.user_session.get("id", "default")
    user_input = message.content.strip()
    
    # Check for commands
    if user_input.startswith("/"):
        command_response = await handle_command(user_input, session_id)
        if command_response:
            await cl.Message(
                content=command_response,
                author="System"
            ).send()
            return
    
    # Regular message processing
    await cl.Message(content="🤔 Thinking...", author="System").send()
    
    result = await chatbot.process_message(session_id, user_input)
    
    await cl.Message(
        content=result["assistant_message"].content,
        author="AI Assistant"
    ).send()

if __name__ == "__main__":
    print("🚀 Starting AI Chatbot...")
    print("📱 UI will be available at: http://localhost:8000")
    print("🔧 Make sure your GEMINI_API_KEY is set in .env file")
    print("⚡ Ready to chat with Gemini AI!")
    print("🏥 Health check available at: http://localhost:8000/health")