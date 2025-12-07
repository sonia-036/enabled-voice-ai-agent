import google.generativeai as genai
from config import GEMINI_API_KEY
from db import save_conversation
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configure API
genai.configure(api_key=GEMINI_API_KEY)

# Load model
model = genai.GenerativeModel("gemini-1.5-flash")


def ask_agent(prompt: str, save_to_db: bool = True, 
              audio_input: str = None, audio_output: str = None) -> str:
    """
    Send a prompt to the AI agent and get a response.
    
    Args:
        prompt: The user's input text
        save_to_db: Whether to save the conversation to database
        audio_input: Optional path to input audio file
        audio_output: Optional path to output audio file
    
    Returns:
        The AI agent's response text
    """
    try:
        response = model.generate_content(prompt)
        reply = response.text
        
        # Save to database if requested
        if save_to_db:
            save_conversation(prompt, reply, audio_input, audio_output)
        
        logger.info(f"Agent response generated successfully")
        return reply
        
    except Exception as e:
        logger.error(f"Error in ask_agent: {str(e)}")
        raise


def ask_agent_with_context(prompt: str, context: str = "") -> str:
    """
    Send a prompt with additional context to the AI agent.
    
    Args:
        prompt: The user's input text
        context: Additional context to include
    
    Returns:
        The AI agent's response text
    """
    full_prompt = f"{context}\n\nUser: {prompt}" if context else prompt
    return ask_agent(full_prompt)
