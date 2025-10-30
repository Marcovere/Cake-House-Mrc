import google.generativeai as genai
import os

def configure_api_key(api_key):
    """
    Configures the Google Generative AI API key.

    Args:
        api_key (str): The API key to use.
    """
    genai.configure(api_key=api_key)

def generate_quote():
    """
    Generates a short motivational quote.

    Returns:
        str: The generated quote.
    """
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = "Create one short, original, positive, and emotionally uplifting motivational or inspirational quote. The quote should be about success, perseverance, peace, faith, self-confidence, hard work, or mindset."
    response = model.generate_content(prompt)
    return response.text

if __name__ == '__main__':
    # It is recommended to use environment variables to store the API key.
    # For example, you can set the GOOGLE_API_KEY environment variable.
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("The GOOGLE_API_KEY environment variable is not set.")

    configure_api_key(api_key)
    quote = generate_quote()
    print(quote)
