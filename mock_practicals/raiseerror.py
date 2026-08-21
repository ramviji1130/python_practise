def check_age(age):
    try:
        if age < 18:
            raise ValueError("Age must be 18 or older")
        print ("Eligible")

    except ValueError as e:
        print("Error", e)

check_age(29)