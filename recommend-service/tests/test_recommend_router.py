import unittest

from fastapi import HTTPException

from app.router.recommend_router import get_authenticated_user_id, router


class RecommendRouterTest(unittest.TestCase):
    def test_health_route_precedes_dynamic_user_route(self):
        self.assertEqual("/api/recommend/health", router.routes[0].path)

    def test_reads_supported_user_id_claims(self):
        self.assertEqual(3, get_authenticated_user_id({"userId": 3}))
        self.assertEqual(4, get_authenticated_user_id({"user_id": "4"}))
        self.assertEqual(5, get_authenticated_user_id({"sub": "5"}))

    def test_rejects_token_without_numeric_user_id(self):
        with self.assertRaises(HTTPException) as error:
            get_authenticated_user_id({"sub": "user@example.com"})

        self.assertEqual(403, error.exception.status_code)


if __name__ == "__main__":
    unittest.main()
