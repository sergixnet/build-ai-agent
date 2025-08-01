import os
from google.genai import types

def write_file(working_directory, file_path, content):
    working_directory_absolute = os.path.abspath(working_directory)
    file_path_absolute = os.path.abspath(os.path.join(working_directory_absolute, file_path))

    if os.path.commonpath([working_directory_absolute, file_path_absolute]) != working_directory_absolute:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'


    try:
        with open(file_path_absolute, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwirtes a file, the file path is constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to write or overwrite, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write or overwrite to a file.",
            ),
        },
        required=['file_path', "content"],
    ),
)
