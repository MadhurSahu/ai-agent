import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import SYSTEM_PROMPT
from functions.call_function import call_function
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file


def main():
    query, verbose = get_query()
    messages = [
        types.Content(role="user", parts=[types.Part(text=query)])
    ]

    available_functions = get_available_functions()
    client = get_client()
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=SYSTEM_PROMPT
        )
    )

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


def get_available_functions():
    return types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file
        ]
    )


def print_response(query, response, verbose):
    if verbose:
        print(f"User prompt: {query}")

    if len(response.function_calls) == 0:
        print(response.text)

    for function_call in response.function_calls:
        function_response = call_function(function_call, verbose)
        if not function_response.parts[0].function_response.response:
            raise Exception("Should have gotten a response")
        if verbose:
            print(f"-> {function_response.parts[0].function_response.response}")

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
