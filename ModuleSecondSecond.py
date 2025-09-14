def dobutok ():
    n = int(input("Input n (n>0) ="))

    if n > 0:
        y = 1
        for i in range(2,2*n+1,2):
            y = y * i
        print("Y =", y)
    else:
        print("The number must be a natural number.")