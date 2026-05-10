
# Mi segunda aplicaion es esta calculadora que pide dos valores los +, -, *, /

# --> Esta es un bucle infinido que se ejecuta continuamente hasta que se encuentra una condición de salida, como un break.
"""Module providing a function printing python version."""

while True:
    try:
        n1 = int(input("Primer numero: "))
        n2 = int(input("Segundo numero: "))
        break
    except:
        print("Esto no es un numero intente de nuevo")

suma = n1 + n2
resta = n1 - n2
multiplicacion = n1 * n2
division = n1 / n2

# --> formato de string esto permite amplicar la cantidad de infromacion de un string y interectuar con variables y metodos.
mensaje = f""" 
Este es el resultado de las operaciones: {n1} y {n2}
El resultado de la suma --> {suma}
El resultado de la resta --> {resta}
El resultado de la multiplicacion --> {multiplicacion}
El resultado de la divicion --> {division}
"""
print(mensaje)
