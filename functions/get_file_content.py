import os

from google.genai import types

from config import FILE_MAX_CHARS
from functions.check_bounds import check_bounds


def get_file_content(working_directory, file_path):
    try:
        work_dir_abs_path, file_abs_path = check_bounds(working_directory, file_path, "list")
        if not os.path.isfile(file_abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(file_abs_path, "r") as file:
            content = file.read(FILE_MAX_CHARS + 1)
            if len(content) > FILE_MAX_CHARS:
                content = content[:FILE_MAX_CHARS] + f'[...File "{file_path}" truncated at {FILE_MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the contents of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to get the content from, relative to the working directory.",
            ),
        },
    ),
)
