import csv
import json

filepath =r"C:\Users\Venkata Ramakrishna\OneDrive\Documents\employee.csv"
def read_csvFile(filepath):
    with open(filepath ,"r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(row)
read_csvFile(filepath)

# read the json file
def read_json_file(filename):
    with open(filename, "r") as jsonfile:
        return json.load(jsonfile)

        # for row in reader["employees"]:
          #  print("ID",row["id"])
           # print("Name",row["name"])
            #print("Salary",row["salary"])

filepath_json = r"C:\Users\Venkata Ramakrishna\OneDrive\Documents\employee_1.json"
data = read_json_file(filepath_json)
print(data)


