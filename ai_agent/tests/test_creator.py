import unittest
from unittest.mock import patch, MagicMock
from ai_agent.src.content_creator.creator import generate_quote, configure_api_key

class TestCreator(unittest.TestCase):

    @patch('ai_agent.src.content_creator.creator.genai.GenerativeModel')
    def test_generate_quote(self, mock_generative_model):
        # Arrange
        mock_instance = MagicMock()
        mock_generative_model.return_value = mock_instance
        mock_instance.generate_content.return_value.text = "This is a test quote."

        # Act
        configure_api_key("test_api_key")
        quote = generate_quote()

        # Assert
        self.assertEqual(quote, "This is a test quote.")
        mock_instance.generate_content.assert_called_once_with("Create one short, original, positive, and emotionally uplifting motivational or inspirational quote. The quote should be about success, perseverance, peace, faith, self-confidence, hard work, or mindset.")

if __name__ == '__main__':
    unittest.main()
