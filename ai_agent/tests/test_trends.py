import unittest
from unittest.mock import patch, MagicMock
from ai_agent.src.trend_finder.trends import get_trending_searches

class TestTrends(unittest.TestCase):

    @patch('ai_agent.src.trend_finder.trends.TrendReq')
    def test_get_trending_searches(self, mock_trend_req):
        # Arrange
        mock_instance = MagicMock()
        mock_trend_req.return_value = mock_instance

        # Mock the pandas DataFrame-like object
        mock_df = MagicMock()
        mock_df[0].tolist.return_value = ['trend1', 'trend2']
        mock_instance.trending_searches.return_value = mock_df

        # Act
        trends = get_trending_searches()

        # Assert
        self.assertEqual(trends, ['trend1', 'trend2'])
        mock_instance.trending_searches.assert_called_once_with(pn='us')

if __name__ == '__main__':
    unittest.main()
