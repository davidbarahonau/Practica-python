# Suma de 1 a N

n = int(input("Ingrese un número: "))
suma = 0

for i in range(1, n + 1):
    suma += i

print("La suma de 1 a", n, "es:", suma)
