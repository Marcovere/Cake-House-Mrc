import unittest
from unittest.mock import patch, MagicMock
from ai_agent.src.video_editor.editor import create_motivational_video, create_image_with_quote

class TestEditor(unittest.TestCase):

    @patch('ai_agent.src.video_editor.editor.CompositeVideoClip')
    @patch('ai_agent.src.video_editor.editor.ImageClip')
    @patch('ai_agent.src.video_editor.editor.TextClip')
    def test_create_motivational_video(self, mock_text_clip, mock_image_clip, mock_composite):
        # Arrange
        mock_quote = "This is a test quote."
        mock_output = "test.mp4"
        mock_background = "background.jpg"

        # Act
        create_motivational_video(mock_quote, mock_output, mock_background)

        # Assert
        self.assertEqual(mock_text_clip.call_count, 2)
        mock_image_clip.assert_called_once_with(mock_background)
        mock_composite.assert_called_once()

    @patch('ai_agent.src.video_editor.editor.CompositeVideoClip')
    @patch('ai_agent.src.video_editor.editor.ImageClip')
    @patch('ai_agent.src.video_editor.editor.TextClip')
    def test_create_image_with_quote(self, mock_text_clip, mock_image_clip, mock_composite):
        # Arrange
        mock_quote = "This is a test quote."
        mock_output = "test.jpg"
        mock_background = "background.jpg"

        # Act
        create_image_with_quote(mock_quote, mock_output, mock_background)

        # Assert
        self.assertEqual(mock_text_clip.call_count, 2)
        mock_image_clip.assert_called_once_with(mock_background)
        mock_composite.assert_called_once()


if __name__ == '__main__':
    unittest.main()
