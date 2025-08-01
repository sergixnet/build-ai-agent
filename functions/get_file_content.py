import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    working_directory_absolute = os.path.abspath(working_directory)
    file_path_absolute = os.path.abspath(os.path.join(working_directory_absolute, file_path))

    if os.path.commonpath([working_directory_absolute, file_path_absolute]) != working_directory_absolute:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(file_path_absolute):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(file_path_absolute, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        return file_content_string
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to get its content, relative to the working directory.",
            ),
        },
        required=['file_path']
    ),
)