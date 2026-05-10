# and, or, not
# and --> Para ser True ambos deben ser True, si alguno es False el resultado sera False
# or --> Solo con que uno de los valores sea True ambos seran True, pero si ambos son False el resultado el False 
# not --> Niega el resultado de una operacion  

gas = False
encendido = True
edad = 15
# if gas and encendido:
#     print("Puedes avanzar") --> Como alguno de los de los valores es False no puede avanzar

# if gas or encendido:
#     print("Puedes avanzar") --> Como al menos uno es True permite avanzar 

# if not gas or encendido:
#     print("Puedes avanzar")--> Este codigo niega el valor de gas volviendo el valor True para que se ejecute 

# if gas and encendido and edad > 17:
#     print("Puedes avanzar")--> En este codigo combinamos los operadores, donde todos los resultados deber ser True para que pase

if not gas and (encendido or edad > 17):
    print("Puedes avanzar")






