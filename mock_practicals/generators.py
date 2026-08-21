import io

def my_decorator(func):
    def wrapper():
        print("before function execution")
        func()
        print("after function execution")

    return wrapper

@my_decorator
def greet():
    print("hello world - Venkat")

greet()


data = io.BytesIO(b"Hello Python")
print(data.read())