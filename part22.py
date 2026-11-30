# *args  - allows one to pass multiple non-key arguments 
# **kwargs - allows one to pass multiple keyword-arguments

'''

def add(*args):
    total = 0
    for arg in args:
        total += arg
    return total


print(add(1, 2, 3))

def display_name(*args):
    for arg in args:
        print(arg, end=" ")

display_name('Junaid', 'Alam')

def print_address(**kwargs):
    # print(type(kwargs))
    for key in kwargs:
        print(kwargs.get(key))

print_address(street="123 Fake Street", city="Detroit", state="MI", zip="12345")

'''

def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    
    for value in kwargs.values():
        print(value, end=" ")


    


shipping_label("Dr.", "Spongbob", "Squarepants", "III", street="123 Fake Street", city="Detroit", state="MI", zip="12345")


