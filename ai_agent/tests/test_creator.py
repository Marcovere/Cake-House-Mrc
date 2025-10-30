import unittest
from unittest.mock import patch, MagicMock
from ai_agent.src.content_creator.creator import generate_script, configure_api_key

class TestCreator(unittest.TestCase):

    @patch('ai_agent.src.content_creator.creator.genai.GenerativeModel')
    def test_generate_script(self, mock_generative_model):
        # Arrange
        mock_instance = MagicMock()
        mock_generative_model.return_value = mock_instance
        mock_instance.generate_content.return_value.text = "This is a test script."
        product_name = "Wireless Charging Pad"
        product_description = "A sleek and fast wireless charging pad for all your devices. No more tangled cables!"
        expected_prompt = (
            f"Create a short (15-60 seconds) and engaging promotional video script "
            f"for the following product: {product_name}.\n\n"
            f"Product description: {product_description}\n\n"
            "The script should be exciting, highlight the key benefits, "
            "and have a strong call to action to buy the product using the link in the bio."
        )

        # Act
        configure_api_key("test_api_key")
        script = generate_script(product_name, product_description)

        # Assert
        self.assertEqual(script, "This is a test script.")
        mock_instance.generate_content.assert_called_once_with(expected_prompt)

if __name__ == '__main__':
    unittest.main()
