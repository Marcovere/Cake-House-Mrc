import unittest
from unittest.mock import patch, MagicMock
from ai_agent.src.video_editor.editor import create_video_with_text

class TestEditor(unittest.TestCase):

    @patch('ai_agent.src.video_editor.editor.CompositeVideoClip')
    @patch('ai_agent.src.video_editor.editor.concatenate_videoclips')
    @patch('ai_agent.src.video_editor.editor.TextClip')
    @patch('ai_agent.src.video_editor.editor.ColorClip')
    def test_create_video_with_text(self, mock_color_clip, mock_text_clip, mock_concatenate, mock_composite):
        # Arrange
        mock_script = "Line 1\nLine 2"
        mock_output = "test.mp4"

        # Act
        create_video_with_text(mock_script, mock_output)

        # Assert
        self.assertEqual(mock_text_clip.call_count, 2)
        mock_concatenate.assert_called_once()
        mock_composite.assert_called_once()

if __name__ == '__main__':
    unittest.main()
