import google.generativeai as genai
import os

def configure_api_key(api_key):
    """
    Configures the Google Generative AI API key.

    Args:
        api_key (str): The API key to use.
    """
    genai.configure(api_key=api_key)

def generate_script(product_name, product_description):
    """
    Generates a promotional video script for a given product.

    Args:
        product_name (str): The name of the product.
        product_description (str): A description of the product.

    Returns:
        str: The generated script.
    """
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = (
        f"Create a short (15-60 seconds) and engaging promotional video script "
        f"for the following product: {product_name}.\n\n"
        f"Product description: {product_description}\n\n"
        "The script should be exciting, highlight the key benefits, "
        "and have a strong call to action to buy the product using the link in the bio."
    )
    response = model.generate_content(prompt)
    return response.text

if __name__ == '__main__':
    # It is recommended to use environment variables to store the API key.
    # For example, you can set the GOOGLE_API_KEY environment variable.
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("The GOOGLE_API_KEY environment variable is not set.")

    configure_api_key(api_key)
    product_name = "Wireless Charging Pad"
    product_description = "A sleek and fast wireless charging pad for all your devices. No more tangled cables!"
    script = generate_script(product_name, product_description)
    print(script)
