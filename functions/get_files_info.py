import os
from functools import reduce

from functions.check_bounds import check_bounds


def get_files_info(working_directory, directory="."):
    try:
        dir_abs_path = check_bounds(working_directory, directory, "list")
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
