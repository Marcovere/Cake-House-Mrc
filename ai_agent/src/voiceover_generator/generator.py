from gtts import gTTS
import os

def create_voiceover(text, output_path):
    """
    Creates a voiceover from the given text and saves it to the output path.

    Args:
        text (str): The text to convert to speech.
        output_path (str): The path to save the generated audio file.
    """
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(output_path)

if __name__ == '__main__':
    # Create an assets directory if it doesn't exist
    if not os.path.exists("assets"):
        os.makedirs("assets")

    create_voiceover("This is a test voiceover.", "assets/test_voiceover.mp3")
