# Determinar el mayor de 3 números

a = float(input("A: "))
b = float(input("B: "))
c = float(input("C: "))

if a > b and a > c:
    mayor = a
elif b > c:
    mayor = b
else:
    mayor = c

print("El número mayor es:", mayor)
