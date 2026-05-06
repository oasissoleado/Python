# #objetivo duplicar este numero hasta que sea <= 100

# numero = 1
# while numero < 100: # --> Con el bucle while esta operacion se repite bajo el objetivo "SIMEPRE QUE SE DE ESTO HAS ESTO OTRO"
#     print(numero)
#     numero *= 2 # --> Toma el valor de numero y lo multiplica por 2, mientras el valor de numero sea menor a 100 despues de la ecuacion 

comando = ""
while comando.lower() != "salir": # --> Siempre y cuadno comando sea distinto "!=" a "salir" / comando.lower() --> No importa como se escribe salir el programa deja de ejecutar
    comando = input("$ ") # --> Permite escribir comando    
    print(comando) # --> Imprime comando 

#Loops infinitos: Es cuando no tenemos una condicion de salida y por ende el While se ejecutaria para siempre 
