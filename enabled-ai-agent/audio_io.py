import sounddevice as sd
import soundfile as sf
import numpy as np
import simpleaudio as sa
import logging
import os
from typing import Optional

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Recording settings
SAMPLE_RATE = 16000  # Gemini STT works best with 16 kHz
CHANNELS = 1         # Mono audio


def record_audio(duration: int = 5) -> np.ndarray:
    """
    Record audio from microphone for fixed duration (seconds)
    
    Args:
        duration: Recording duration in seconds
    
    Returns:
        numpy array of audio samples
    """
    try:
        print(f"🎙 Recording for {duration} seconds...")
        audio = sd.rec(int(duration * SAMPLE_RATE), samplerate=SAMPLE_RATE,
                       channels=CHANNELS, dtype="float32")
        sd.wait()
        print("✔ Recording finished.")
        logger.info(f"Audio recorded: {duration} seconds")
        return audio
    except Exception as e:
        logger.error(f"Error recording audio: {str(e)}")
        raise


def record_until_enter() -> np.ndarray:
    """
    Start recording when user presses Enter.
    Stop recording when user presses Enter again.
    Useful for real-time agent workflows.
    
    Returns:
        numpy array of audio samples
    """
    try:
        input("👉 Press ENTER to start recording...")
        print("🎙 Recording... Press ENTER to stop.")

        sd.default.samplerate = SAMPLE_RATE
        sd.default.channels = CHANNELS

        # Record continuously until user presses Enter again
        audio_buffer = []

        def callback(indata, frames, time, status):
            if status:
                logger.warning(f"Audio callback status: {status}")
            audio_buffer.append(indata.copy())

        stream = sd.InputStream(callback=callback)
        stream.start()

        input()  # Wait for Enter to stop
        stream.stop()
        print("✔ Recording stopped.")

        # Combine all chunks
        audio = np.concatenate(audio_buffer, axis=0)
        logger.info(f"Recording completed: {len(audio) / SAMPLE_RATE:.2f} seconds")
        return audio
        
    except Exception as e:
        logger.error(f"Error in record_until_enter: {str(e)}")
        raise


def save_audio(filename: str, audio: np.ndarray) -> None:
    """
    Save numpy audio array to WAV file.
    
    Args:
        filename: Output file path
        audio: Audio data as numpy array
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(filename) or ".", exist_ok=True)
        sf.write(filename, audio, SAMPLE_RATE)
        logger.info(f"Audio saved to {filename}")
        print(f"💾 Saved audio to {filename}")
    except Exception as e:
        logger.error(f"Error saving audio: {str(e)}")
        raise


def play_audio(wav_file_path: str) -> None:
    """
    Play a WAV audio file (used for TTS output).
    
    Args:
        wav_file_path: Path to WAV file to play
    """
    try:
        if not os.path.isfile(wav_file_path):
            raise FileNotFoundError(f"Audio file not found: {wav_file_path}")
        
        print(f"🔊 Playing: {wav_file_path}")
        wave_obj = sa.WaveObject.from_wave_file(wav_file_path)
        play_obj = wave_obj.play()
        play_obj.wait_done()
        logger.info(f"Finished playing: {wav_file_path}")
        
    except Exception as e:
        logger.error(f"Error playing audio: {str(e)}")
        raise

