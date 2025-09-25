from functions.check_bounds import check_bounds


def write_file(working_directory, file_path, content):
    try:
        file_abs_path = check_bounds(working_directory, file_path, "write to")
        open(file_abs_path, "w").write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as err:
        return f"Error: {err}"
