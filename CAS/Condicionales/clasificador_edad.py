# Clasificador de edades

edad = int(input("Ingrese su edad: "))

if edad < 12:
    print("Niño")
elif edad < 18:
    print("Adolescente")
elif edad < 60:
    print("Adulto")
else:
    print("Adulto mayor")
