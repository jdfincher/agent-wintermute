import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    path = os.path.join(working_directory, file_path)
    working_abs = os.path.abspath(working_directory)
    full_abs_path = os.path.abspath(path)

    if not full_abs_path.startswith(working_abs):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory.'

    if not os.path.exists(full_abs_path):
        return f'Error: File "{file_path}" not found.'

    if not full_abs_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        process = subprocess.run(['python',full_abs_path,*args],stdout=subprocess.PIPE,stderr=subprocess.PIPE, timeout=30, text=True)
        std_out = f'STDOUT: {process.stdout}'
        std_err = f'STDERR: {process.stderr}'
        code = f'Process exited with code {process.returncode}'
        if process.returncode != 0:
            return f'{std_out}\n{std_err}\n{code}'
        if not process.stdout and not process.stderr:
            return f'No output Produced'
        return f'{std_out}\n{std_err}'
    except Exception as e:
        return f'Error: excuting Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file with the python3 interpreter in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "args": types.Schema(
                type=types.Type.STRING,
                description="A list of arguments to invoke when running the python3 interpreter or defined in the python file must be formatted as python list with enclosing []."
            ),    
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the python file, relative to the working directory.",
            ),
            
        },
    ),
)
