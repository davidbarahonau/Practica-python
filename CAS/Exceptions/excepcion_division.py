# Manejo de excepciones

try:
    a = float(input("A: "))
    b = float(input("B: "))
    print("Resultado:", a / b)
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero.")
except ValueError:
    print("Error: Debe ingresar números válidos.")
