import json


def remove_duplicates_from_jsonfile(jsonfile1):
    with open(jsonfile1,"r")as file:
        data = json.load(file)

    unique_data = []
    for record in data:
        if record not in unique_data:
            unique_data.append(record)

    with open("unique_" + jsonfile1, "w") as file:
        json.dump(unique_data, file, indent=4)

    return unique_data


filepathjson1 = r"C:\Users\Venkata Ramakrishna\OneDrive\Documents\employee_1.json"

remove_duplicates_from_jsonfile(filepathjson1)