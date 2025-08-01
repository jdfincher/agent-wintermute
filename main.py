import os
import sys
from google import genai
from dotenv import load_dotenv
from google.genai import types
from prompt import system_prompt
from functions.get_files_info import *
from functions.get_file_content import *
from functions.write_file import *
from functions.run_python import *



def contents_check():
    try:
        contents = sys.argv[1]
    except IndexError:
        print("Usage: python3 main.py <'input query to gemini'>")
        sys.exit(1)
    return contents

def call_function(function_call_part, verbose=False):
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    func_name = function_call_part.name
    func_args = function_call_part.args
    func_args['working_directory'] = './calculator'

    funcs = {
        'get_file_content' : get_file_content,
        'get_files_info'   : get_files_info,
        'write_file'       : write_file,
        'run_python_file'  : run_python_file
    }
    
    if func_name in funcs:
        result_of_call = funcs[func_name](**func_args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=func_name,
                    response={"result": result_of_call},
                )
            ],
        )


    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=func_name,
                response={"error": f"Unknown function: {func_name}"},
            )
        ],
    )

def check_response(call_response, list_of_responses):
    for response in call_response.candidates:
        list_of_responses.append(response.content)

def main():
    
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )

    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    model_name = "gemini-2.0-flash-001"
    contents = contents_check()

    messages = [types.Content(role="user", parts=[types.Part(text=contents)])]
    response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        )
    )
    check_response(response,messages)

    def spin_that_puppy_up():
        try:
            count = 0
            while count <= 20:
                new_response = client.models.generate_content(
                    model=model_name,
                    contents=messages,
                    config=types.GenerateContentConfig(
                        tools=[available_functions], system_instruction=system_prompt)
                )
                count += 1
                check_response(new_response, messages)
                check_func_calls(new_response)
                if not new_response.function_calls and new_response.text:
                    return print(f'Final response: \n {new_response.text}')
        except Exception as e:
            print("Error: {e}")   

    def verbose_check():
        if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
            print(f"User prompt: {contents_check()}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            true = True
            return true

    verb_true = verbose_check()

    def check_func_calls(response):
        if response.function_calls:
            for function in response.function_calls:
                #print(f"Calling function: {function.name}({function.args})")
                call_result = call_function(function, verbose=verb_true )
                call_message = call_result.parts[0].function_response
                if not call_message:
                    raise IndexError    
                if verb_true == True:
                    print(f"-> {call_message.response}")
                
                tool_message = types.Content(role="tool", parts=[types.Part(function_response=call_message)])
                messages.append(tool_message)

    spin_that_puppy_up()
            
if __name__ == "__main__":
    main()
