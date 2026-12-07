#decorators:do decoration on top of something,
#wrapper around your function:preserve meta data

from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper():
        print("before functioon runs")
        func()
        print("after functioon runs")
    return wrapper#@my_decorator
def greet():
    print("hello from decorators class from chaicode")


