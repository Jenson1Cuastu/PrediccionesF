from __future__ import annotations
import os
import requests

from dotenv import load_dotenv
from src.core.config import BASE_URL


load_dotenv()


class APIFootballClient:
    """Client for communicating with API-Football"""

    def __init__(self) -> None:
        self.base_url = BASE_URL
        self.api_key = os.getenv("API_FOOTBALL_KEY")
        if not self.api_key:
            raise ValueError(
                "API_FOOTBALL_KEY not found in .env file."
            )
        self.headers = {
            "x-apisports-key": self.api_key
        }

    def _get(self, endpoint: str, params: dict | None = None):

        url = f"{self.base_url}{endpoint}"
        response = requests.get(
            url=url,
            headers=self.headers,
            params=params,
            timeout=30
        )
        response.raise_for_status()
        return response.json()

    def get_leagues(self) -> dict:
        """
        Retrieve all avaliable football leagues
        """
        return self._get("/leagues")
