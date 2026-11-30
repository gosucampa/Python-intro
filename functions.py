def hello():
    print('Hello world')

hello()

def pi():
    return 3.1415926

print(f'pi = {pi()}')

def greet(name):
    print(f'Hello {name}!')

greet('John')

def get_circumference(radius):
    return 2 * pi() * radius

res = get_circumference(5)
print(f'Circumference = {res}')