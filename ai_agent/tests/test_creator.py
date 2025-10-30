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

        # Act
        configure_api_key("test_api_key")
        script = generate_script("test_topic")

        # Assert
        self.assertEqual(script, "This is a test script.")
        mock_instance.generate_content.assert_called_once_with("Create a short, engaging video script about the following trending topic: test_topic")

if __name__ == '__main__':
    unittest.main()
