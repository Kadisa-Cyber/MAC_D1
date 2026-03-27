a = float(input("Digite o A: \n"))
b = float(input("Digite o B: \n"))
c = float(input("Digite o C: \n"))

delta = (b*b) - (4*a*c)

x1 = (-(b) + (delta**0.5))/(2*a)
x2 = (-(b) - (delta**0.5))/(2*a)

print(f"As raizes são: {x1} e {x2}")
print(delta)
print(a)
print(b)
print(c)