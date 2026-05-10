# for se utiliza para iterar una lista de elementos, por ejemplo tenemos un usuario con su nombre y apellido y queremos agregar el nombre_completo esto nos funciona para esta parte 
# for tambien se utiliza para buscar elementos 

# for numero in range(5): # --> En este caso el codigo permite imprimir el valor listado 
#     print(numero)

# for numero in range(5):
#     print(numero, numero * "Hola, mundo")

# for else


# Este codigo lo que realiza es una iteracion de los numeros del 0-4 y cuando encuentra el numero deseado se detiene 
#como lo hace? --> Lista con range del 0-4, luego lee los resultados y lo condiciona con las variables existentes 
#luego imprime el resultado encontrado y se detiene con break para no continuar iterando el range.

# buscar = 3
# for numero in range(5):
#     print(numero)
#     if numero == buscar:
#         print("Numero encontrado", buscar)
#         break

buscar = 23
for numero in range(25):
    print(numero)
    if numero == buscar:
        print("numero encontrado", buscar)
        break
