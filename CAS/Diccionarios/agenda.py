# Agenda simple

agenda = {}
n = int(input("¿Cuántos contactos desea agregar? "))

for _ in range(n):
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    agenda[nombre] = telefono

print("\nAgenda completa:")
for nombre, telefono in agenda.items():
    print(nombre, "->", telefono)
