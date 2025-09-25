import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    query, verbose = get_query()
    messages = [
        types.Content(role="user", parts=[types.Part(text=query)])
    ]

    client = get_client()
    response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages)

    print_response(query, response, verbose)


def get_query():
    args = sys.argv
    if len(args) < 2 or args[1] == "--verbose":
        print("Usage: uv run main.py <query> [--verbose]")
        sys.exit(1)

    verbose = len(args) > 2 and args[2] == "--verbose"

    return args[1], verbose


def get_client():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    return genai.Client(api_key=api_key)


def print_response(query, response, verbose):
    if verbose:
        print(f"User prompt: {query}")

    print(response.text)

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
