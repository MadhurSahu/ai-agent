import os
from functools import reduce


def get_files_info(working_directory, directory="."):
    try:
        work_dir_path = os.path.join(".", working_directory)
        work_dir_abs_path = os.path.abspath(work_dir_path)
        dir_path = os.path.join(working_directory, directory)
        dir_abs_path = os.path.abspath(dir_path)
        if not dir_abs_path.startswith(work_dir_abs_path):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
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
