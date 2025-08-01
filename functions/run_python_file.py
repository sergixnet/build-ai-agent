import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    working_directory_absolute = os.path.abspath(working_directory)
    file_path_absolute = os.path.abspath(os.path.join(working_directory_absolute, file_path))


    if os.path.commonpath([working_directory_absolute, file_path_absolute]) != working_directory_absolute:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
   
    if not os.path.exists(file_path_absolute):
        return f'Error: File "{file_path}" not found.'
   
   
    if not file_path.endswith('.py'):
        f'Error: "{file_path}" is not a Python file.'

    try:
        args = ["python", file_path] + args
        result = subprocess.run(timeout=30, capture_output=True, cwd=working_directory_absolute, args=args)

        message = f"STDOUT: {result.stdout}\n"
        message += f"STDERR: {result.stderr}\n"

        if result.returncode != 0:
            message +=  "Process exited with code X\n"

        if  not result.stdout:
            message +=  "No output produced."

        return message
    except subprocess.SubprocessError as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file, the file path is constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to get its content, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="The list of arguments to run with the file. If args are not provided it will be an empty list.",
            ),
        },
        required=['file_path'],
    ),
)