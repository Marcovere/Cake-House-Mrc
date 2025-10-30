import unittest
from unittest.mock import patch, MagicMock
from ai_agent.src.voiceover_generator.generator import create_voiceover
import os

class TestVoiceoverGenerator(unittest.TestCase):

    @patch('ai_agent.src.voiceover_generator.generator.gTTS')
    def test_create_voiceover(self, mock_gtts):
        # Arrange
        mock_instance = MagicMock()
        mock_gtts.return_value = mock_instance
        output_path = "test.mp3"

        # Act
        create_voiceover("test text", output_path)

        # Assert
        mock_gtts.assert_called_once_with(text="test text", lang='en', slow=False)
        mock_instance.save.assert_called_once_with(output_path)

if __name__ == '__main__':
    unittest.main()
