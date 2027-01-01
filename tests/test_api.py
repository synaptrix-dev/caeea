from pathlib import Path

from dotenv import dotenv_values
from openai import OpenAI, AuthenticationError, APIConnectionError, RateLimitError

ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = ROOT / ".env"


def main() -> int:
    api_key = dotenv_values(ENV_FILE).get("OPENAI_API_KEY")
    if not api_key:
        print("[ERROR] OPENAI_API_KEY is missing or empty in the workspace .env file.")
        return 1

    try:
        response = OpenAI(api_key=api_key).models.list()
        print("[SUCCESS] API key authenticated!")
        print(f"Accessible models: {len(response.data)}")
        return 0
    except AuthenticationError:
        print("[ERROR] Authentication failed. Check the key and project authorization.")
    except RateLimitError:
        print("[ERROR] Request was rate limited or project quota is unavailable.")
    except APIConnectionError:
        print("[ERROR] Could not connect to OpenAI API.")
    except Exception as error:
        print(f"[ERROR] API check failed ({type(error).__name__}); details omitted.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
