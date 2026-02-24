x1 = -2
x2 = 4
dx = 1

a = 1
b = 1
c = 1

def F(x, a, b, c):
    if (a + b)/c > 0 and x != 0:
        return c * x / (a + b)
    elif x == 0:
        return 0
    else:
        return a * x**2 - b*x + c

x = x1
while x <= x2:
    print(f"x = {x:2d}, F(x) = {F(x, a, b, c):.2f}")
    x+=dx