import unittest
from unittest.mock import AsyncMock, Mock, patch

from app.client.course_client import CourseServiceClient


class CourseServiceClientTest(unittest.IsolatedAsyncioTestCase):
    async def test_rejects_unexpected_response_shape(self):
        response = Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"error": "unexpected"}

        with patch("app.client.course_client.httpx.AsyncClient") as client_class:
            client = client_class.return_value.__aenter__.return_value
            client.post = AsyncMock(return_value=response)

            result = await CourseServiceClient().get_recommendation_data([])

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
