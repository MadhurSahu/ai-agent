import os

from config import FILE_MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        work_dir_path = os.path.join(".", working_directory)
        work_dir_abs_path = os.path.abspath(work_dir_path)
        file_joined_path = os.path.join(working_directory, file_path)
        file_abs_path = os.path.abspath(file_joined_path)
        if not file_abs_path.startswith(work_dir_abs_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(file_abs_path, "r") as file:
            content = file.read(FILE_MAX_CHARS + 1)
            if len(content) > FILE_MAX_CHARS:
                content = content[:FILE_MAX_CHARS] + f'[...File "{file_path}" truncated at {FILE_MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"
