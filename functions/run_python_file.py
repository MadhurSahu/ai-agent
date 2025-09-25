import os.path
import subprocess

from google.genai import types

from functions.check_bounds import check_bounds


def run_python_file(working_directory, file_path, args=None):
    if args is None:
        args = []
    try:
        file_abs_path, work_dir_abs_path = check_bounds(working_directory, file_path, "execute")
        if not os.path.exists(file_abs_path):
            return f'Error: File "{file_path}" not found.'
        if not file_abs_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        try:
            completed = subprocess.run(["python3", file_path] + args, cwd=work_dir_abs_path, timeout=30,
                                       capture_output=True)
            out = "STDOUT: "
            out += "No output produced" if len(completed.stdout) == 0 else completed.stdout.decode("utf-8")
            out += f"STDERR: {completed.stderr.decode("utf-8")}"
            if completed.returncode != 0:
                out += f"Process existed with code {completed.returncode}"
            return out
        except Exception as e:
            return f"Error: executing Python file: {e}"
    except Exception as e:
        return f"Error: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python (.py) file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the python file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments to pass to the python file.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A single argument"
                )
            )
        },
    ),
)
