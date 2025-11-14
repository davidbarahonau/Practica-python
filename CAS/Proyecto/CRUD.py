import json

# Cargar datos
def cargar():
    try:
        with open("estudiantes.json", "r") as f:
            return json.load(f)
    except:
        return []

# Guardar datos
def guardar(estudiantes):
    with open("estudiantes.json", "w") as f:
        json.dump(estudiantes, f, indent=4)

# Añadir estudiante
def agregar(estudiantes):
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    carrera = input("Carrera: ")

    estudiantes.append({
        "nombre": nombre,
        "edad": edad,
        "carrera": carrera
    })
    guardar(estudiantes)
    print("Estudiante agregado.\n")

# Mostrar todos
def mostrar(estudiantes):
    for i, est in enumerate(estudiantes):
        print(f"{i+1}. {est['nombre']} - {est['edad']} años - {est['carrera']}")
    print()

# Editar estudiante
def editar(estudiantes):
    mostrar(estudiantes)
    idx = int(input("Seleccione número a editar: ")) - 1

    if 0 <= idx < len(estudiantes):
        estudiantes[idx]["nombre"] = input("Nuevo nombre: ")
        estudiantes[idx]["edad"] = int(input("Nueva edad: "))
        estudiantes[idx]["carrera"] = input("Nueva carrera: ")

        guardar(estudiantes)
        print("Modificado.\n")

# Eliminar estudiante
def eliminar(estudiantes):
    mostrar(estudiantes)
    idx = int(input("Seleccione número a eliminar: ")) - 1

    if 0 <= idx < len(estudiantes):
        estudiantes.pop(idx)
        guardar(estudiantes)
        print("Eliminado.\n")

# Menú principal
def menu():
    est = cargar()

    while True:
        print("=== SISTEMA ESTUDIANTES ===")
        print("1. Agregar")
        print("2. Mostrar")
        print("3. Editar")
        print("4. Eliminar")
        print("5. Salir")

        op = input("Opción: ")

        if op == "1":
            agregar(est)
        elif op == "2":
            mostrar(est)
        elif op == "3":
            editar(est)
        elif op == "4":
            eliminar(est)
        elif op == "5":
            break
        else:
            print("Opción inválida\n")

menu()
