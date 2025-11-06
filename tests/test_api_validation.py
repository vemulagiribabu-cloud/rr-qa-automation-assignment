import requests


class TestAPI:
    BASE_URL = "https://api.themoviedb.org/3"
    API_KEY = "add494e96808c55b3ee7f940c9d5e5b6"

    def test_popular_movies_api_status(self):
        url = f"{self.BASE_URL}/movie/popular"
        params = {"api_key": self.API_KEY, "language": "en-US", "page": 1}

        response = requests.get(url, params=params)
        assert response.status_code == 200, "Expected 200 OK"
        assert "results" in response.json(), "Missing 'results' key"

    def test_invalid_api_key(self):
        url = f"{self.BASE_URL}/movie/popular"
        params = {"api_key": "INVALID_KEY"}

        response = requests.get(url, params=params)
        assert response.status_code == 401, "Expected 401 Unauthorized"
