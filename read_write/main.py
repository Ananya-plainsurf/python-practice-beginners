# python writing file (.txt,.json,.csv)
import json

txt_data = "I like mutton kosha!"
employees = ["Alex", "Adam", "Venkat", "Abhi"]

file_path = "C:/Users/debos/OneDrive/Documents/python-beginner/read_write/output.json"
data = {
    "info": txt_data,
    "employees": [
        {"message": txt_data, "employee": employee} for employee in employees
    ],
}
with open(file_path, "w") as file:
    # file.write(txt_data) this is for the txt file
    json.dump(data, file, indent=4)
    print(f"json file '{file_path}' was created")

# csv file
import csv

file_path_csv = (
    "C:/Users/debos/OneDrive/Documents/python-beginner/read_write/output.csv"
)

employees2 = [
    ["Name", "Age", "Job"],
    ["spongebob", 30, "Cook"],
    ["Patrick", 37, "Unemployed"],
    ["Sandy", 27, "Scientist"],
]

with open(file_path_csv, "w", newline="") as file:
    writer = csv.writer(file)
    for row in employees2:
        writer.writerow(row)
    print(f"csv file '{file_path_csv}' is created")


file_path_txt = (
    "C:/Users/debos/OneDrive/Documents/python-beginner/read_write/output.txt"
)

txt_data_1 = "Hey there man"
employees3 = ["Adam", "Ram", "Sham", "Max"]
with open(file_path_txt, "w") as file:
    file.write(txt_data_1 + "\n")
    for emp in employees3:
        file.write(emp + "\n")
    print(f"Text file '{file_path_txt}' was created")


# text file read
try:
    with open(file_path_txt, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print(f"file '{file_path_txt}' was not found")
except PermissionError:
    print(f"file '{file_path_txt}' has no permission")


# json file read
try:
    with open(file_path, "r") as file:
        content = json.load(file)
        print(content)
except FileNotFoundError:
    print(f"file '{file_path_txt}' was not found")
except PermissionError:
    print(f"file '{file_path_txt}' has no permission")
except TypeError:
    print(f"file '{file_path_txt}' has issue with load")

# csv module
try:
    with open(file_path_csv, "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
except FileNotFoundError:
    print(f"file '{file_path_txt}' was not found")
except PermissionError:
    print(f"file '{file_path_txt}' has no permission")
except TypeError:
    print(f"file '{file_path_txt}' has issue with load")
