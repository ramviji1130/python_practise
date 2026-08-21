class Employee:
    def __init__(self,name,salary,department):
        self.name = name
        self.salary =salary
        self.department = department

    #Method1
    def Display_empDetails(self):
        print(f"Employee Name: {self.name}")
        print(f"Employee Salary: {self.salary}")
        print(f"Employee department: {self.department}")

    #Method 2
    def Calculate_bonus(self):
        bonus = self.salary * 0.10
        print(f"Employee bonus: {bonus}")

    #Method3
    def increase_salry(self,amount):
        self.salary += amount
        print(f"Employee salary: {self.salary}")

    #Method4
    def change_department(self,department):
        self.department = department
        print(f"Employee department: {self.department}")

    #method 5
    def greeting(self):
        print("Hello Venkat")


objEmp = Employee("Venkat",100000,"IT")
objEmp.Display_empDetails()
objEmp.Calculate_bonus()
objEmp.increase_salry(100000)
objEmp.change_department("HR")
objEmp.greeting()