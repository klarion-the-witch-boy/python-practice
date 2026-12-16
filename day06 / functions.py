#1
def greet(name):
    print(f"Hi {name}!")

greet("Sam")
greet("Alex")
greet("Tom")

#2
def square(n):
    return n * n

print(square(4))

def double(n):
    return n * 2

print(double(7))

#3
def print_stars(count):
    for i in range(count):
        print("*")

print_stars(3)