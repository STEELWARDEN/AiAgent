import os
import subprocess
from google.genai import types



def get_files_info(working_directory, directory="."):
  full_path = os.path.join(working_directory, directory)
  abs_full_path = os.path.abspath(full_path)
  abs_working_directory = os.path.abspath(working_directory)

  if not abs_full_path.startswith(abs_working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
  
  if not os.path.isdir(abs_full_path):
        return f'Error: "{directory}" is not a valid directory'
  

  result_lines = []
  for entry in os.listdir(abs_full_path):
            entry_path = os.path.join(abs_full_path, entry)
            try:
                size = os.path.getsize(entry_path)
                is_dir = os.path.isdir(entry_path)
                result_lines.append(f"- {entry}: file_size={size} bytes, is_dir={is_dir}")
            except Exception as e:
                return f"Error: Failed to access '{entry}': {str(e)}"

  return "\n".join(result_lines)


def get_file_content(working_directory, file_path):
     
  try:
     MAX_CHARS = 10000
     file_path = os.path.join(working_directory, file_path)
     abs_file_path = os.path.abspath(file_path)
     abs_working_directory = os.path.abspath(working_directory)
     if not abs_file_path.startswith(abs_working_directory):
          return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
     
     if not os.path.isfile(abs_file_path):
          return f'Error: File not found or is not a regular file: "{file_path}"'
     
     file = []

     with open(abs_file_path, "r", encoding="utf-8") as f:
         full_content = f.read()

         if len(full_content) > MAX_CHARS:
               truncated = full_content[:MAX_CHARS]
               file.append(f'{truncated} + "File {file_path} truncated at {MAX_CHARS} characters"')
         else:
               file.append(full_content)

     return "\n".join(file)
  


  except Exception as e:
       return f"Error: {str(e)}"
  


def write_file(working_directory, file_path, content):
  try:
     file_path = os.path.join(working_directory, file_path)
     abs_file_path = os.path.abspath(file_path)
     abs_working_directory = os.path.abspath(working_directory)
     if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
     
     if not os.path.exists(file_path):
          os.makedirs(os.path.dirname(file_path), exist_ok=True)
      
     with open(file_path, "w") as f:
        f.write(content)
      
     return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
      





  except Exception as e:
       return f"Error: {str(e)}"
  







def run_python_file(working_directory, file_path, args=[]):
    try:
     original_file_path = file_path
     file_path = os.path.join(working_directory, file_path)
     abs_file_path = os.path.abspath(file_path)
     abs_working_directory = os.path.abspath(working_directory)
     if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot execute "{original_file_path}" as it is outside the permitted working directory'
     
     if not os.path.exists(abs_file_path):
          return f'Error: File "{original_file_path}" not found.'
      
     if not abs_file_path.endswith(".py"):
         return f'Error: "{original_file_path}" is not a Python file.'
     
     try:
        result = subprocess.run(
            ["python3", abs_file_path] + args,
            timeout=30,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=abs_working_directory,
            text=True
        )

        output_lines = []

        if result.stdout.strip():
            output_lines.append("STDOUT:\n" + result.stdout)
        if result.stderr.strip():
            output_lines.append("STDERR:\n" + result.stderr)

        if result.returncode != 0:
            output_lines.append(f"Process exited with code {result.returncode}")

        if not output_lines:
            return "No output produced."

        return "\n".join(output_lines)
     except Exception as e:
        return f"Error: executing Python file: {e}"

    except Exception as e:
        return f"Error: {str(e)}"
    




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



schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the content of a specific file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to retrieve content from, relative to the working directory.",
            ),
        },
    ),
)

                








schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            )}))

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file, creating directories as needed, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write to, relative to the working directory.",
            )}))

    
      

          
     







