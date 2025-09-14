import math


def sqrt_formula ():
    m = float(input("Input m (m>3) ="))

    if m > 3:
        z = math.sqrt((m+3)/(m-3))
        print("Z =", z)
    else:
        print("It is impossible to calculate the square root of a negative number.")

def dobutok ():
    n = int(input("Input n (n>0) ="))

    if n > 0:
        y = 1
        for i in range(2,2*n+1,2):
            y = y * i
        print("Y =", y)
    else:
        print("The number must be a natural number.")

sqrt_formula()
dobutok()