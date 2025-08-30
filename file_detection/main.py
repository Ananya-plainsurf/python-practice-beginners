# python file detection

import os

file_path = r"c:\\Users\\debos\\OneDrive\\Documents\\python-beginner\\file_detection"
# print(os.path.exists(file_path), os.getcwd())
if os.path.exists(file_path):
    print(f"This location '{file_path}' exists")
else:
    print(f"This location '{file_path}' doesn't exist ")
