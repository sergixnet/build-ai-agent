import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    working_directory_absolute = os.path.abspath(working_directory)
    directory_absolute = os.path.abspath(os.path.join(working_directory_absolute, directory))

    if os.path.commonpath([working_directory_absolute, directory_absolute]) != working_directory_absolute:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(directory_absolute):
        return f'Error: "{directory}" is not a directory'
    
    content = []

    try:
        for item in  os.listdir(directory_absolute):
            item_path = os.path.join(directory_absolute, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)

            line = f'- {item}: file_size={file_size} bytes, is_dir={is_dir}'
            content.append(line)
    except Exception as e:
        return f"Error: {e}"

    return '\n'.join(content)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)