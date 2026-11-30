from pyexpat.errors import messages


def barmen(age):
    vol = 42 if age >= 18 else 1.5
    print(f'Max vol fo age {age} is {vol}')

age = 25
barmen(age)
age = 17
barmen(age)

def check_role_admin(role):
    return 'Allowed' if role == 'Administrators' else 'Forbidden (403)'
    # message = 'Allowed' if role == 'Administrators' else 'Forbidden (403)'
    # return message
