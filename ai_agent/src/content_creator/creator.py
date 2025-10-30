import google.generativeai as genai
import os

def configure_api_key(api_key):
    """
    Configures the Google Generative AI API key.

    Args:
        api_key (str): The API key to use.
    """
    genai.configure(api_key=api_key)

def generate_script(topic):
    """
    Generates a video script for a given topic.

    Args:
        topic (str): The topic to generate the script for.

    Returns:
        str: The generated script.
    """
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = f"Create a short, engaging video script about the following trending topic: {topic}"
    response = model.generate_content(prompt)
    return response.text

if __name__ == '__main__':
    # It is recommended to use environment variables to store the API key.
    # For example, you can set the GOOGLE_API_KEY environment variable.
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("The GOOGLE_API_KEY environment variable is not set.")

    configure_api_key(api_key)
    script = generate_script("Google's new AI model")
    print(script)
