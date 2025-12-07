import os
import speech_recognition as sr
from pydub import AudioSegment
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def prepare_voice_file(path: str) -> str:
    """
    Converts the input audio file to WAV format if necessary and returns the path to the WAV file.
    """
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Audio file not found: {path}")
    
    file_ext = os.path.splitext(path)[1].lower()
    
    if file_ext == '.wav':
        return path
    elif file_ext in ('.mp3', '.m4a', '.ogg', '.flac'):
        try:
            audio_file = AudioSegment.from_file(path, format=file_ext[1:])
            wav_file = os.path.splitext(path)[0] + '.wav'
            audio_file.export(wav_file, format='wav')
            logger.info(f"Converted {file_ext} to WAV: {wav_file}")
            return wav_file
        except Exception as e:
            logger.error(f"Error converting audio file: {str(e)}")
            raise
    else:
        raise ValueError(f'Unsupported audio format: {file_ext}')


def transcribe_audio(audio_data, language: str = "en-US") -> str:
    """
    Transcribes audio data to text using Google's speech recognition API.
    """
    try:
        r = sr.Recognizer()
        text = r.recognize_google(audio_data, language=language)
        logger.info(f"Audio transcribed successfully")
        return text
    except sr.UnknownValueError:
        logger.error("Could not understand audio")
        raise ValueError("Could not understand the audio. Please speak clearly.")
    except sr.RequestError as e:
        logger.error(f"API request error: {str(e)}")
        raise


def write_transcription_to_file(text: str, output_file: str) -> None:
    """
    Writes the transcribed text to the output file.
    """
    try:
        os.makedirs(os.path.dirname(output_file) or ".", exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        logger.info(f"Transcription saved to {output_file}")
    except Exception as e:
        logger.error(f"Error writing transcription file: {str(e)}")
        raise


def speech_to_text(input_path: str, output_path: str = None, language: str = "en-US") -> str:
    """
    Transcribes an audio file at the given path to text and optionally writes to output file.
    
    Args:
        input_path: Path to input audio file
        output_path: Optional path to save transcribed text
        language: Language code (default: en-US)
    
    Returns:
        The transcribed text
    """
    try:
        wav_file = prepare_voice_file(input_path)
        with sr.AudioFile(wav_file) as source:
            audio_data = sr.Recognizer().record(source)
            text = transcribe_audio(audio_data, language)
            
            if output_path:
                write_transcription_to_file(text, output_path)
            
            print('Transcription:')
            print(text)
            return text
            
    except Exception as e:
        logger.error(f"Error in speech_to_text: {str(e)}")
        raise


if __name__ == '__main__':
    print('Please enter the path to an audio file (WAV, MP3, M4A, OGG, or FLAC):')
    input_path = input().strip()
    if not os.path.isfile(input_path):
        print('Error: File not found.')
        exit(1)
    else:
        print('Please enter the path to the output file (optional):')
        output_path = input().strip()
        print('Please enter the language code (e.g. en-US):')
        language = input().strip() or "en-US"
        try:
            speech_to_text(input_path, output_path if output_path else None, language)
        except Exception as e:
            print('Error:', e)
            exit(1)
