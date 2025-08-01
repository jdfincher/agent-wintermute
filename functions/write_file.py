import os
from google.genai import types

def write_file(working_directory, file_path, content):
    path = os.path.join(working_directory, file_path)
    working_abs = os.path.abspath(working_directory)
    full_abs_path = os.path.abspath(path)
    dir_path = os.path.dirname(full_abs_path)

    if not full_abs_path.startswith(working_abs):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        os.makedirs(dir_path, exist_ok=True)
        with open(full_abs_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes contents to a file, constrained to the working directory. Will overwrite file_path if file_path exists already and create the file and all needed sub directories if it doesn't.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to write contents to, relative to the working directory.",
            ),
            "content" : types.Schema(
                type=types.Type.STRING,
                description="The contents to write to the file"
            )
        },
    ),
)
