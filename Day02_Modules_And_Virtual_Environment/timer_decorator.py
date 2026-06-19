import time
def timer(func):
    def wrapper():
        start=time.time()
        func()
        end=time.time()
        print(f"Execution time: {end-start} seconds")
    return wrapper
@timer
def count():
    for i in range(1000000):
        pass
count()