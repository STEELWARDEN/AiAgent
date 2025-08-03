import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types
import functions.get_files_info as func







load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

system_prompt = """
You are a helpful AI coding agent.


When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- Write or overwrite files (requires both a file path and the content to write)
- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
If you do not know what files exist yet, always begin by calling the get_files_info function to obtain a list of available code files before answering or asking the user for clarification.
"""

content = ""

verbose = False

available_functions = types.Tool(
    function_declarations=[
        func.schema_get_files_info, func.schema_get_file_content, func.schema_run_python_file, func.schema_write_file
    ]
)

function_map = {
    "get_files_info": func.get_files_info,
    "get_file_content": func.get_file_content,
    "run_python_file": func.run_python_file,
    "write_file": func.write_file,
}

def call_function(function_call_part, verbose=False):
    function_call_part.args["working_directory"] = "./calculator"  

    if(verbose):
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    print(f" - Calling function: {function_call_part.name}")
    func = None
    for f in function_map.keys():
            if f == function_call_part.name:
                func = function_map[f]
                break
                
    if func == None:
         return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_call_part.name,
            response={"error": f"Unknown function: {function_call_part.name}"},
        )
    ],
)
    

    result = func(**function_call_part.args)
    return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_call_part.name,
            response={"result": result},
        )
    ],
)
                 
            
        
         

         
           
        







if len(sys.argv)> 1:
  content = sys.argv[1]
  if(len(sys.argv) > 2 and sys.argv[2] == "--verbose"):
    verbose = True

else:
  print("No input detected")
  sys.exit(1)
  
  

messages = [
    types.Content(role="user", parts=[types.Part(text=content)]),
]
config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
)



try:
    for i in range(20):
        response = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages, config=config)
        for candidate in response.candidates:
          messages.append(candidate.content)
          function_response_parts = []
          has_function_call = False
          final_message = None
          for part in candidate.content.parts:
                 if hasattr(part, "function_call") and part.function_call:
                     tool_response = call_function(part.function_call, verbose)
                     function_response_parts.append(tool_response.parts[0])
                     has_function_call = True
                 elif hasattr(part, "text") and part.text:
                   final_message = part.text
                   done = True
        if function_response_parts:
            messages.append(types.Content(role="tool", parts=function_response_parts))

        if (final_message is not None) and (not has_function_call):
            print(final_message)
            break
except Exception as e:
    print(f"An error occurred: {e}")
    
        
            

    








    
        





if verbose:
    print(f'User prompt: {content}')
    print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
    print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
