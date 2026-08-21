import pandas as pd
import json

def remove_duplicates_from_text(textfile):

    with open(textfile,"r") as files:
        lines = files.readlines()
        unique_data = list(dict.fromkeys(line.strip() for line in lines))
        return unique_data

filepath = r"C:\Users\Venkata Ramakrishna\OneDrive\Documents\names.txt"
result = remove_duplicates_from_text(filepath)
print(result)

# remove duplicate values from the CSV file

def remove_duplicates_from_csv(csvfile):
    df =pd.read_csv(csvfile)
    #return df
    print(f"Before removing duplicates\n {df}")

    df = df.drop_duplicates(subset = ["empname"])

    print(f"After removing duplicates\n {df}")

filepathcsv = r"C:\Users\Venkata Ramakrishna\OneDrive\Documents\employee.csv"
remove_duplicates_from_csv(filepathcsv)

#remove duplicate values in JSON file using pandas
def remove_duplicates_from_json(jsonfile):
    jf = pd.read_json(jsonfile)
    print(f"Before removing duplicates in JSON file\n {jf}")
    jf = jf.drop_duplicates()
    print(f"After removing duplicates in JSON file\n {jf}")

filepathjson = r"C:\Users\Venkata Ramakrishna\OneDrive\Documents\employee_1.json"

remove_duplicates_from_json(filepathjson)

