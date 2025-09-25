import os
from functools import reduce

from google.genai import types

from functions.check_bounds import check_bounds


def get_files_info(working_directory, directory="."):
    try:
        work_dir_abs_path, dir_abs_path = check_bounds(working_directory, directory, "list")
        if not os.path.isdir(dir_abs_path):
            return f'Error: "{directory}" is not a directory'
        files = os.listdir(dir_abs_path)
        out = str(
            reduce(
                lambda acc, file:
                acc + f"- {file}: file_size={os.path.getsize(dir_abs_path + "/" + file)} bytes, is_dir={os.path.isdir(dir_abs_path + "/" + file)}\n",
                files,
                ""
            )
        ).rstrip()
        return out
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
