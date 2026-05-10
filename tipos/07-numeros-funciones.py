# --> round devuelve el numero al cual ss encuentre mas cerca
import math
print(round(1.3))
print(round(1.7))
print(round(1.5))

# -->abs Nos entrega el valor absoluto del numero que le pasemos(Quita el signo negativo)
print(abs(-55))
print(abs(77))

# El modulo es otro archivo que podemos importar y tiene codido python en este caso el mmodulo math
# https://docs.python.org/3/library/math.html
# .ceil --> toma el numero y lo lleva al superior mas cercano
print(math.ceil(1.1))

# .floor --> toma el numero y lo lleva al mas cercano hasta abajo
print(math.floor(1.9999999))

# .isnan -->  Duelve el valor que no corresponde a un numero
print(math.isnan(22))
# print(math.isnan("22"))

# .pow --> nos permite elevar un nummero a la potencia
print(math.pow(10, 2))  # =100

# .sqrt --> Saca la raiz cuadrada de un numero
print(math.sqrt(9))
