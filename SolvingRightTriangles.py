import math

def find_hypotenuse(a, b):
    return math.sqrt(a**2 + b**2)

def find_b(c, a):
    return math.sqrt(c**2 - a**2)

def find_a(c, b):
    return math.sqrt(c**2 - b**2)

while True:
    #asking user for which side they need to solve for
    askinguser = input("Enter side a, b or c.").lower()

    #calculating the hypotenuse (side c) using the pythagorean theorem (c = sqrt(a^2 + b^2))
    if askinguser == "c":
        a = float(input("Enter the value of a."))
        b = float(input("Enter the value of b."))
        c = find_hypotenuse(a, b)
        print("The hypotenuse is:", c)

    #calculating the value of side b, using pythagorean theorem
    elif askinguser == "b":
        a = float(input("Enter the value of a."))
        c = float(input("Enter the value of c"))
        b = find_b(c, a)
        print("Side b is:", b)

    #calculating the value of side a, given sides b and c
    elif askinguser == "a":
        b = float(input("Enter the value of b."))
        c = float(input("Enter the value of c"))
        a = find_a(c, b)
        print("Side a is:", a)

    #if user input is invalid, the following will print
    else:
        print("I didn't get that, enter side a, b or c.")
    


