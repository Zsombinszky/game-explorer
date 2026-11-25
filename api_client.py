import os
from pathlib import Path

import requests
from dotenv import load_dotenv

BASE_URL = "https://api.rawg.io/api"
load_dotenv(Path(__file__).resolve().parent / ".env")


def get_json(endpoint: str, params: dict, action: str, details: str) -> dict | None:
    api_key = os.getenv("RAWG_API_KEY", "").strip()
    if not api_key or api_key == "your_api_key_here":
        print("RAWG_API_KEY is missing. Check your .env file.")
        return None

    query_params = {**params, "key": api_key}
    status = "ERROR"
    try:
        response = requests.get(
            f"{BASE_URL}{endpoint}", params=query_params, timeout=10
        )
        status = str(response.status_code)
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, dict):
            raise ValueError("Expected a dictionary.")
        return data
    except requests.exceptions.Timeout:
        status = "TIMEOUT"
        print("the request timed out.")
    except requests.exceptions.HTTPError:
        print(f"HTTP error: {status}")
    except ValueError:
        status = "INVALID_JSON"
        print("Invalid API response")
    except requests.exceptions.RequestException:
        print("Could not connect to RAWG")
    return None


def get_game_details(game_id: int) -> dict | None:
    return get_json(f"/games/{game_id}", {}, "DETAILS", f"game_id={game_id}")
