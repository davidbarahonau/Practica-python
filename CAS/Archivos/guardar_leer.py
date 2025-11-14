# Guardar y leer un archivo

texto = input("Escriba algo para guardar: ")

with open("mi_archivo.txt", "w") as f:
    f.write(texto)

print("\nContenido guardado. Leyendo...")

with open("mi_archivo.txt", "r") as f:
    print(f.read())
