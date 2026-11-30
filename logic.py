# Logical operators "and", "or", "not"
from zoneinfo import reset_tzpath


def check_army(age):
    return 18 <= age < 45
    #return age >= 18 and age < 45

check = check_army(20)
print(f'Is the person eligible for the army {check}')
check = check_army(17)
print(f'Is the person eligible for the army {check}')
check = check_army(50)
print(f'Is the person eligible for the army {check}')