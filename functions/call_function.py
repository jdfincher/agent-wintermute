from functions.get_file_content import get_file_content
from function.get_files_info import get_files_info
from function.write_file import write_file
from function.run_python import run_python_file
from google.genai import types

def call_function(function_call_part, verbose=False):
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    
    print(f" - Calling function: {function_call_part.name}")
    
    func_name = function_call_part.name
    func_args = function_call_part.args
    func_args['working_directory'] = './calculator'

    funcs = {
        'get_file_content' : get_file_content(),
        'get_files_info'   : get_files_info(),
        'write_file'       : write_file(),
        'run_python_file'  : run_python_file()
    }
    
    for func in funcs:
        
        if func_name in funcs[func]:
            result_of_call = funcs[func](**func_args)
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"result": result_of_call},
                    )
                ],
            )


        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {func_name}"},
                )
            ],
        )

