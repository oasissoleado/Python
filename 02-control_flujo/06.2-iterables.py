buscar = int(input("Pasame un numero: "))
for numero in range(5):
    print(numero)
    if numero == buscar:
        print("numero encontrado", buscar)
        break
else:
    print("NO se encontro el numero")


#Iterables (Lidtas, Tuplas,Strings)

for char in "Ultimate python": # --> Identidica el tipo de dato y lo imprime por pantalla
    print(char)