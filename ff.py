x1 = -2
x2 = 3
dx = 1

a = 1
b = 4
c = 2

def F(x, a, b, c):
    if x*a > 0 and x!=0:
        return  b / x
    elif x*a <= 0:
        return c*(x**2) - b


x = x1
while x <= x2:
    print(f"x = {x:2d}, F(x) = {F(x, a, b, c):.2f}")
    x += dx
