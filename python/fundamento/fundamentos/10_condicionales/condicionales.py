num = 15
if num > 20:
   print("Número mayor a 20")
else:
   print("Número menor a 20")
'''
La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
Es decir que vamos a imprimir "Número menor a 20"
'''
num = 101
if num > 50:
   print("Número mayor a 50")
elif num > 100:
   print("Número mayor a 100")
else:
   print("Número menor a 10")
'''
A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
Es por eso que solo imprimirá: "Número mayor a 50"
'''
if num < 60:
   print("Número menor a 50")

#No se cumple con la condicional, por lo que no se ejecuta el bloque de código
#🔢 Operadores lógicos y comparación
#Te presentamos una tabla con los operadores lógicos que puedes utilizar en tus desarrollos de Python.

#Operador	Descripción	Ejemplo
#==	igual	7 == 7 es verdadero (True)
#7 == 8 es falso (False)
#!=	distinto	7 != 7 es False
#7 != 8 es True
#>	mayor que	7 > 8 es False
#8 > 7 es True
#>=	mayor o igual que	7 >= 8 es False
#7 >= 7 es True
#<	menor que	7 < 8 es True
#8 < 7 es False
#<=	menor o igual que	7 <= 7 es True
#8 <= 7 es False
#and	dos o más expresiones verdaderas	(7 < 8) and (10 < 11) es True
#(7 < 8) and (10 > 11) es False
#(7 > 8) and (10 > 11) es False
#or	al menos una expresión verdadera	(7 < 8) or (10 < 11) es True
#(7 < 8) or (10 > 11) es True
#(7 > 8) or (10 > 11) es False
#not	invierte el valor	not True es False
#not False es True
#not 7 > 8 es True
#not 7 < 8 es False
