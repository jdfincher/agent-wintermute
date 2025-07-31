import os
import sys
from google import genai
from dotenv import load_dotenv
from google.genai import types
from prompt import system_prompt
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import write_file

def contents_check():
    try:
        contents = sys.argv[1]
    except IndexError:
        print("Usage: python3 main.py <'input query to gemini'>")
        sys.exit(1)
    return contents

def main():
    
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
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
            tools=[available_functions], system_instruction=system_prompt)
    )

    def verbose_check():
        if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
            print(f"User prompt: {contents_check()}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            

    def check_func_calls():
        if response.function_calls:
            for func in response.function_calls:
                print(f"Calling function: {func.name}({func.args})")
        else:
            print(response.text)

    verbose_check()
    check_func_calls()
        
if __name__ == "__main__":
    main()
