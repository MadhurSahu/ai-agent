import os

from config import FILE_MAX_CHARS
from functions.check_bounds import check_bounds


def get_file_content(working_directory, file_path):
    try:
        file_abs_path = check_bounds(working_directory, file_path, "list")
        if not os.path.isfile(file_abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(file_abs_path, "r") as file:
            content = file.read(FILE_MAX_CHARS + 1)
            if len(content) > FILE_MAX_CHARS:
                content = content[:FILE_MAX_CHARS] + f'[...File "{file_path}" truncated at {FILE_MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"
