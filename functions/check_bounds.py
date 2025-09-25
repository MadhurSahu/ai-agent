import os


def check_bounds(working_directory, file_path, oper):
    work_dir_path = os.path.join(".", working_directory)
    work_dir_abs_path = os.path.abspath(work_dir_path)
    file_joined_path = os.path.join(working_directory, file_path)
    file_abs_path = os.path.abspath(file_joined_path)
    if not file_abs_path.startswith(work_dir_abs_path):
        raise Exception(f'Cannot {oper} "{file_path}" as it is outside the permitted working directory')

    return work_dir_abs_path, file_abs_path
