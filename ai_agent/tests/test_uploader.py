import unittest
from unittest.mock import patch, MagicMock
from ai_agent.src.youtube_uploader.uploader import upload_video, get_authenticated_service

class TestUploader(unittest.TestCase):

    @patch('ai_agent.src.youtube_uploader.uploader.MediaFileUpload')
    @patch('ai_agent.src.youtube_uploader.uploader.build')
    def test_upload_video(self, mock_build, mock_media_file_upload):
        # Arrange
        mock_youtube = MagicMock()
        mock_build.return_value = mock_youtube

        mock_request = MagicMock()
        mock_youtube.videos.return_value.insert.return_value = mock_request

        # Simulate the response from the API
        mock_request.next_chunk.return_value = (None, {'id': 'test_video_id'})

        tags = ["motivation", "inspiration", "success"]

        # Act
        upload_video(mock_youtube, "test.mp4", "title", "description", "28", tags)

        # Assert
        mock_youtube.videos().insert.assert_called_once()

        # Check that the body of the request is correct
        _, kwargs = mock_youtube.videos().insert.call_args
        self.assertEqual(kwargs['body']['snippet']['tags'], tags)

        mock_request.next_chunk.assert_called_once()

if __name__ == '__main__':
    unittest.main()
