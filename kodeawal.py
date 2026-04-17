def p(x, y):
    z = 0
    for i in x:
        if i > 50:
            z = z + i * y
        else:
            z = z + i
    print("hasil:", z)

data = [10, 60, 30, 80]
p(data, 2)