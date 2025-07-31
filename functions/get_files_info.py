import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    path = os.path.join(working_directory,directory)
    working_abs = os.path.abspath(working_directory)
    full_abs_path = os.path.abspath(path)
    if not full_abs_path.startswith(working_abs):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
    if not os.path.isdir(full_abs_path):
        return f'Error: "{directory}" is not a directory'
    else:
        paths = os.listdir(path)
        results = []
        for item in paths:
            try:
                name = item
                path = os.path.join(full_abs_path,item)
                size = os.path.getsize(path)
                isdir = os.path.isdir(path)
                results.append(f"-{name}: file_size={size} bytes, is_dir={isdir}")
            except Exception as e:
                return f"Error: {e}"
        
        return "\n".join(results)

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
