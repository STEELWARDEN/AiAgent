import functions.get_files_info as get_files_info


print(get_files_info.run_python_file("calculator", "main.py"))
print(get_files_info.run_python_file("calculator", "main.py", ["3 + 5"]))
print(get_files_info.run_python_file("calculator", "tests.py"))
print(get_files_info.run_python_file("calculator", "../main.py"))
print(get_files_info.run_python_file("calculator", "../main.py", ["3 + 5"]))
print(get_files_info.run_python_file("calculator", "nonexistent.py"))



