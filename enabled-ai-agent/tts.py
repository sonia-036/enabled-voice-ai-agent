import pyttsx3
import argparse
import traceback
import sys
import logging
from typing import Optional

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize parser
parser = argparse.ArgumentParser()

# Adding optional arguments
parser.add_argument("-t", "--text", help="string input")
parser.add_argument("-l", "--language", help="english or hindi")
parser.add_argument("-a", "--accent", help="indian, australian, us & uk")
parser.add_argument("-g", "--gender", help="male or female")
parser.add_argument("-i", "--index", help="reader index, start from zero.")
parser.add_argument("-s", "--speed", help="speech rate (0.5-2.0)", type=float)
parser.add_argument("-v", "--volume", help="volume (0.0-1.0)", type=float)
parser.add_argument("-o", "--output", help="output audio file path")

# Read arguments from command line
args = parser.parse_args()

# Default values
text_to_read = "Hi there! I'll read text for you."
gender = "male"
language = "english"
accent = "us"
speech_rate = 1.0
volume = 1.0
output_file = None

# if text args passed in cli
if args.text:
    text_to_read = args.text

# if language args passed in cli
if args.language:
    language = args.language
    if language == "hindi":
        accent = "indian"

# if accent args passed in cli
if args.accent:
    accent = args.accent

# if gender args passed in cli
if args.gender:
    gender = args.gender

# if speed args passed in cli
if args.speed:
    speech_rate = args.speed

# if volume args passed in cli
if args.volume:
    volume = args.volume

# if output file specified
if args.output:
    output_file = args.output


def filter_rule(voice, gender, language, accent, default):
    """Filter voice based on specified criteria."""
    if default:
        return voice.gender in gender and voice.languages[0] == (language + '_' + accent)
    return voice.languages[0] == (language + '_' + accent) or voice.name in ["default", "Alex"]


def filter_voice(voices, gender, language, accent, default=True):
    """Filtering voices based on given criteria."""
    filter_list = [voice for voice in voices if filter_rule(
        voice, gender, language, accent, default)]
    if len(filter_list):
        return filter_list
    return filter_voice(voices, gender, language, accent, False)


def update_language(reader, language, accent, gender):
    """Update reader's language, accent and gender."""
    # Audio Type Selection Criteria
    languages = {"english": "en", "hindi": "hi"}
    genders = {"male": ["VoiceGenderMale", "male"], "female": ["VoiceGenderFemale", "female"], "none": ["None"]}
    accents = {"indian": "IN", "us": "US", "australian": "AU", "uk": "GB"}

    # getting list of filtered voices based on selection criteria
    filtered_voice_list = filter_voice(reader.getProperty(
        'voices'), genders[gender], languages[language], accents[accent])

    if len(filtered_voice_list):
        # Displaying the details of filtered voices
        print("AVAILABLE READERS")
        for index, voice in enumerate(filtered_voice_list):
            print("\nVoice Index : %d" % index)
            print("ID: %s" % voice.id)
            print("Name: %s" % voice.name)
            print("Age: %s" % voice.age)
            print("Gender: %s" % voice.gender)
            print("Languages Known: %s" % voice.languages)

        index = 0
        try:
            if args.index and filtered_voice_list[int(args.index)]:
                index = int(args.index)
        except IndexError:
            pass

        print("\n%s is reading for you." % filtered_voice_list[index].name)
        # applying the voice of selected reader
        reader.setProperty('voice', filtered_voice_list[index].id)
    else:
        print("No reader available.\nAlex is reading for you.")


def text_to_speech(text: str, language: str = "english", accent: str = "us", 
                   gender: str = "male", output_path: Optional[str] = None) -> None:
    """
    Convert text to speech with specified parameters.
    
    Args:
        text: Text to convert to speech
        language: Language (english, hindi)
        accent: Accent (us, uk, indian, australian)
        gender: Gender (male, female)
        output_path: Optional path to save audio file
    """
    try:
        # initialize the reading engine
        reader = pyttsx3.init()
        
        # Set speech rate and volume
        reader.setProperty('rate', speech_rate)
        reader.setProperty('volume', volume)
        
        # updating readers language, accent and gender before reading text.
        update_language(reader, language, accent, gender)

        # read the given text
        reader.say(text)

        # Save to file if specified
        if output_path:
            reader.save_to_file(text, output_path)
            logger.info(f"Audio saved to {output_path}")

        # Execution of reading process
        reader.runAndWait()

        # Finish the reading process
        reader.stop()
        
    except OSError as error:
        logger.error(f"OSError: {error}")
        traceback.print_exception(*sys.exc_info())
        print("There is a chance that some required system lib is missing, install the lib and try again")
        
    except Exception as error:
        logger.error(f"Error in text_to_speech: {error}")
        traceback.print_exception(*sys.exc_info())
        print("Something went wrong; please report the issue at https://github.com/vishalnagda1/text-to-speech/issues")


try:
    # initialize the reading engine
    reader = pyttsx3.init()
    
    # Set speech rate and volume
    reader.setProperty('rate', speech_rate)
    reader.setProperty('volume', volume)
    
    # updating readers language, accent and gender before reading text.
    update_language(reader, language, accent, gender)

    # read the given text
    reader.say(text_to_read)

    # Save to file if specified
    if output_file:
        reader.save_to_file(text_to_read, output_file)
        logger.info(f"Audio saved to {output_file}")

    # Execution of reading process
    reader.runAndWait()

    # Finish the reading process
    reader.stop()

except OSError as error:
    logger.error(f"OSError: {error}")
    traceback.print_exception(*sys.exc_info())
    print("There is a chance that some required system lib is missing, install the lib and try again")

except Exception as error:
    logger.error(f"Error: {error}")
    traceback.print_exception(*sys.exc_info())
    print("Something went wrong; please report the issue at https://github.com/vishalnagda1/text-to-speech/issues")
