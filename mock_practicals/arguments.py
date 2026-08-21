#positional Arguments

#Ex-1
def add(a,b):
    print(a+b)

add(10,20)

#Ex-2
def data(name,age):
    print("name " +name)
    print("age " +age)

data("venkata" , "30")

#Ex-3
def multiply(a,b,c):
    print(a*b*c)

multiply(10,20,30)

# Keyword Arguments

#Ex-1
def student(name,age):
    print(f"Keyword Arguments1: Name: {name},Age: {age}")

student(age = 30,name = 'venkata')

#Ex-2
def employee(name,salary):
    print(f"Keyword Arguments2: Name: {name},Salary: {salary}")

employee(salary = 100000,name = 'venkata')

#Ex-3

def address(name,city):
    print(f"Keyword Arguments3: Name: {name},City: {city}")

address( city = 'London',name= 'Venkat')

# Default Arguments
#Ex-1
def retention(rate = 20):
    print(rate)
retention()

#Ex-2
def empsal_cal(salary, bonus = 200000):
    print(f"Default Arguments2 -Emp salay calculation: {salary+bonus}")

empsal_cal(1000000)

#Ex-3
def attendees(name,type ="Celebration"):
    print(f"Default Arguments3: Name: {name},Type: {type}")

attendees("venkat")


# Variable-length Arguments
# *args
#Ex-1

def summation(*numbers):
    print(f"Variable-length Arguments1: Numbers: {sum(numbers)}")

summation(10,20,30)
#Ex-2
def categories(*names):
    print(f"Variable-length Arguments2: Names: {names}")
categories("Bonus","compensation","Insurence")
#Ex-3
def multiplication(*numbers):
    result = 1
    for n in numbers:
        result *= n
    print(f"Variable-length Arguments3: Numbers: {result}")

multiplication(10,20,30)

#** kwargs
#Ex-1

def address (**details):
    print(f"Variable-length Arguments1-1: Details: {details}")

address(name= "venkat",city= "London")
#Ex-2
def EmployeeDetails(**details):
    for key,value in details.items():
        print(f"Variable-length Arguments2-2: {key}: {value}")
EmployeeDetails(name= "venkat",age= 30,Salary= 100000)

#Ex-3

def profile(**data):
    print("Name", data.get("name"))
    print("City", data.get("city"))

profile(name = "Venkat",city= "London")







