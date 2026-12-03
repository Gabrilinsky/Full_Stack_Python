#Incluir la variablenum en la impresión con interpolación
num =  int(input("Ingresa un numero: ")) # Tipo int ---> Numérico
if num > 20:
   print(f"Número (num) mayor a 20")
else:
   print(f"Número (num) menor a 20")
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


# Ingresar una clasificación y comprobar su es:
# Sobresaliente > 5
# Aprobado > 4
# Reprobado < 4

nota = float(input("Ingrese su nota: "))
if nota <= 7 and nota >= 6:
   print("Sobresaliente")
elif nota > 4.0:
   print("Aprobado")
elif nota > 1:
   print("Reprobado")