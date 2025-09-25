from google.genai import types

from functions.check_bounds import check_bounds


def write_file(working_directory, file_path, content):
    try:
        work_dir_abs_path, file_abs_path = check_bounds(working_directory, file_path, "write to")
        open(file_abs_path, "w").write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as err:
        return f"Error: {err}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write contents to a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to write content into, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written to the file specified in the file_path",
            )
        },
    ),
)
