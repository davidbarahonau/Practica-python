# Operaciones con listas

lista = []
cantidad = int(input("¿Cuántos números desea ingresar? "))

for _ in range(cantidad):
    num = float(input("Número: "))
    lista.append(num)

print("Lista ingresada:", lista)
print("Promedio:", sum(lista)/len(lista))
print("Mayor:", max(lista))
print("Menor:", min(lista))
