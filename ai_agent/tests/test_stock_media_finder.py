import unittest
from unittest.mock import patch, MagicMock
from ai_agent.src.stock_media_finder.finder import get_background_media

class TestStockMediaFinder(unittest.TestCase):

    @patch('ai_agent.src.stock_media_finder.finder.requests.get')
    @patch('ai_agent.src.stock_media_finder.finder.API')
    def test_get_background_media(self, mock_api, mock_get):
        # Arrange
        mock_api_instance = MagicMock()
        mock_api.return_value = mock_api_instance

        mock_video = MagicMock()
        mock_video.video_files[0].link = "http://test.com/video.mp4"
        mock_api_instance.get_videos.return_value = [mock_video]

        mock_photo = MagicMock()
        mock_photo.src = {'original': "http://test.com/image.jpg"}
        mock_api_instance.get_photos.return_value = [mock_photo]

        mock_response = MagicMock()
        mock_response.content = b"test media content"
        mock_get.return_value = mock_response

        # Act
        get_background_media("test_api_key", "test_query", "test.mp4", "test.jpg")

        # Assert
        mock_api_instance.search_videos.assert_called_once_with("test_query", page=1, results_per_page=1)
        mock_api_instance.search_photos.assert_called_once_with("test_query", page=1, results_per_page=1)
        self.assertEqual(mock_get.call_count, 2)


if __name__ == '__main__':
    unittest.main()
