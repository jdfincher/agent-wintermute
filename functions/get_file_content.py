import os
from functions.config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):

    path = os.path.join(working_directory,file_path)
    working_abs = os.path.abspath(working_directory)
    full_abs_path = os.path.abspath(path)
    
    if not full_abs_path.startswith(working_abs):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_abs_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    else:
        file = full_abs_path
        with open(file, "r") as f:
            try:
                file_contents = f.read(MAX_CHARS + 1)
                if len(file_contents) > MAX_CHARS:
                    return file_contents[:MAX_CHARS] + f'[...File "{file_path}" truncated at {str(MAX_CHARS)} characters'
                else:
                    return file_contents
            except Exception as e:
                return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists file contents truncated to 10000 max characters, constrained to the working directory, if truncated last line will notate this.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to list contents from, relative to the working directory.",
            ),
        },
    ),
)
