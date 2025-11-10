elementos = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10',]
elementos_a_borrar = ['2', '4', '6', '8', '10'] #Numeros pares

resultado = list(filter(lambda x: x not in elementos_a_borrar, elementos))
print(resultado)
