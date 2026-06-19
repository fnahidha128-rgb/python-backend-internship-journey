def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Function {func.__name__} returned: {result}")
        return result
    return wrapper
@log_call
def add(a, b):
    return a + b
    print("Result:", a + b)
@log_call
def greet(name):
    print("Hello", name)
@log_call
def square(num):
    print("Square:", num * num)
add(10, 20)
greet("Fathima")
square(5)
      