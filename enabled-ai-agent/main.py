#!/usr/bin/env python3
"""
Integrated AI Voice Agent
Combines speech recognition, AI agent, and text-to-speech capabilities.
"""

import argparse
import logging
from agent import ask_agent, ask_agent_with_context
from stt import speech_to_text
from tts import text_to_speech
from audio_io import record_audio, record_until_enter, save_audio, play_audio
from db import init_db, get_conversation_history, save_conversation
import os
from typing import Optional

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def text_mode():
    """Run the agent in text input mode."""
    print("=" * 50)
    print("🤖 AI Agent - Text Mode")
    print("Type 'exit' to quit, 'history' to see previous conversations")
    print("=" * 50 + "\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() == "exit":
                print("Goodbye!")
                break
                
            if user_input.lower() == "history":
                print("\n📜 Conversation History:")
                history = get_conversation_history(limit=5)
                for item in history:
                    print(f"\nID: {item[0]} | {item[3]}")
                    print(f"  You: {item[1][:100]}...")
                    print(f"  AI: {item[2][:100]}...")
                continue

            if not user_input:
                continue

            reply = ask_agent(user_input)
            print(f"AI: {reply}\n")
            
        except KeyboardInterrupt:
            print("\nInterrupted. Goodbye!")
            break
        except Exception as e:
            logger.error(f"Error in text mode: {str(e)}")
            print(f"Error: {str(e)}\n")


def voice_mode():
    """Run the agent in voice input/output mode."""
    print("=" * 50)
    print("🎙️  AI Agent - Voice Mode")
    print("=" * 50 + "\n")

    while True:
        try:
            print("\nOptions:")
            print("1. Record audio")
            print("2. Load audio file")
            print("3. Back to main menu")
            
            choice = input("Choose option (1-3): ").strip()

            if choice == "3":
                break

            if choice == "1":
                # Record audio
                audio = record_until_enter()
                audio_file = "temp_recording.wav"
                save_audio(audio_file, audio)
                
                # Transcribe
                print("\nTranscribing...")
                user_text = speech_to_text(audio_file)
                
                # Get AI response
                print("\nGetting AI response...")
                reply = ask_agent(user_text, audio_input=audio_file)
                print(f"\nAI Response:\n{reply}\n")
                
                # Convert to speech
                print("Converting to speech...")
                output_audio = "agent_response.wav"
                text_to_speech(reply, output_path=output_audio)
                
                # Play audio
                play_audio(output_audio)
                
                # Clean up
                if os.path.exists(audio_file):
                    os.remove(audio_file)

            elif choice == "2":
                # Load audio file
                audio_path = input("Enter audio file path: ").strip()
                if not os.path.isfile(audio_path):
                    print("File not found!")
                    continue
                
                # Transcribe
                print("Transcribing...")
                user_text = speech_to_text(audio_path)
                
                # Get AI response
                print("\nGetting AI response...")
                reply = ask_agent(user_text, audio_input=audio_path)
                print(f"\nAI Response:\n{reply}\n")
                
                # Convert to speech
                print("Converting to speech...")
                output_audio = "agent_response.wav"
                text_to_speech(reply, output_path=output_audio)
                
                # Play audio
                play_audio(output_audio)
                
            else:
                print("Invalid option!")
                
        except KeyboardInterrupt:
            print("\nInterrupted.")
            break
        except Exception as e:
            logger.error(f"Error in voice mode: {str(e)}")
            print(f"Error: {str(e)}")


def file_mode(input_file: str, output_file: Optional[str] = None):
    """Process audio file from command line."""
    try:
        if not os.path.isfile(input_file):
            print(f"Error: File not found - {input_file}")
            return
        
        print(f"Processing: {input_file}")
        
        # Transcribe
        print("Transcribing audio...")
        user_text = speech_to_text(input_file)
        
        # Get AI response
        print("Getting AI response...")
        reply = ask_agent(user_text, audio_input=input_file)
        print(f"\nAI Response:\n{reply}\n")
        
        # Save output if requested
        if output_file:
            with open(output_file, 'w') as f:
                f.write(f"Input: {user_text}\n\nResponse: {reply}")
            print(f"Response saved to: {output_file}")
            
    except Exception as e:
        logger.error(f"Error in file mode: {str(e)}")
        print(f"Error: {str(e)}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="AI Voice Agent")
    parser.add_argument("--file", help="Process audio file")
    parser.add_argument("--output", help="Output file for text response")
    parser.add_argument("--mode", choices=["text", "voice", "file"], default="text", help="Mode to run")
    
    args = parser.parse_args()
    
    # Initialize database
    init_db()
    
    if args.file:
        file_mode(args.file, args.output)
    elif args.mode == "voice":
        voice_mode()
    else:
        text_mode()


if __name__ == "__main__":
    main()

