import os
import sys

from dotenv import load_dotenv
from google import genai


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    query = get_query()
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=query)
    print(response.text)
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


def get_query():
    args = sys.argv
    if len(args) < 2:
        print("Usage: uv run main.py <query>")
        sys.exit(1)
    return args[1]


if __name__ == "__main__":
    main()
