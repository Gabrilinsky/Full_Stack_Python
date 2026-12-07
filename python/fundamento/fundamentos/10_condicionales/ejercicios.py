# Guía de Ejercicios: Lógica Fundamental
# I. Interacción y Condicionales (Básico)
# 1. Números Pares Dinámicos
# Desarrolla un programa que solicite al usuario cuántos números pares desea ver ($n$). El programa debe imprimir los primeros $n$ números pares positivos.

num = 2,4,6

# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.

ano_nacimiento = int(input("Ingresa tu año de nacimiento:"))

edad = 2026 - ano_nacimiento

print(f"Tu edad es: (edad)")

if edad >= 18:
    print("Ya eres mayor de edad, Acceso Permitido")
else:
    print("Eres menor de edad.")
    print("Te faltan", 18 - edad, "Acceso denegado")

# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, aplica un 15% de descuento. Muestra el subtotal, el descuento aplicado y el total final.
precio = float(input("Ingresa el precio del producto: "))
cantidad = int(input("Ingresa la cantidad comprada: "))

subtotal = precio * cantidad
descuento = subtotal * 0.15 if subtotal > 100 else 0.0
total_final = subtotal - descuento

print(f"Subtotal: ${subtotal:.2f}")
print(f"Descuento aplicado: ${descuento:.2f}")
print(f"Total final: ${total_final:.2f}")



# 4. Clasificador de Números
# Pide un número al usuario e indica si es: Positivo-Par, Positivo-Impar, Negativo-Par, Negativo-Impar o Cero.
numero = int(input("Ingresa un número entero: "))

if numero == 0:
    clasificacion = "Cero"
elif numero > 0:
    clasificacion = "Positivo-Par" if numero % 2 == 0 else "Positivo-Impar"
else:
    clasificacion = "Negativo-Par" if numero % 2 == 0 else "Negativo-Impar"

print(f"Clasificación: {clasificacion}")


# II. Iteraciones y Bucles (Intermedio)

# 5. Tabla de Multiplicar Personalizada
# Solicita un número entero y muestra su tabla de multiplicar del 1 al 12, pero solo muestra los resultados que sean múltiplos de 3.

numero = int(input("Ingresa un número entero: "))

print(f"Múltiplos de 3 en la tabla del {numero} (1 al 12):")
for i in range(1, 13):
    resultado = numero * i
    if resultado % 3 == 0:
        print(f"{numero} x {i} = {resultado}")

# 6. Sumatoria con Centinela
# Crea un programa que pida números continuamente y los sume. El ciclo debe terminar cuando el usuario ingrese un número negativo. Al final, muestra la suma total (sin incluir el negativo).

suma_total = 0

while True:
    numero = float(input("Ingresa un número (negativo para terminar): "))
    if numero < 0:
        break
    suma_total += numero

print(f"Suma total (sin incluir el negativo): {suma_total}")


# 7. Contador de Vocales
# Pide al usuario una frase o palabra. Utiliza un bucle para recorrer la cadena y contar cuántas vocales tiene en total.
texto = input("Ingresa una frase o palabra: ")
vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
contador = 0

for caracter in texto:
    if caracter in vocales:
        contador += 1

print(f"Total de vocales: {contador}")
# 8. Validación de Contraseña
# Define una contraseña en una variable. Pide al usuario que la intente adivinar. Tienes un máximo de 3 intentos; si falla los 3, bloquea el acceso.
# III. Manejo de Arreglos / Listas (Avanzado)
contrasena_correcta = "python123"
intentos_maximos = 3
acceso_concedido = False

for intento in range(1, intentos_maximos + 1):
    clave = input(f"Intento {intento}/{intentos_maximos} - Ingresa la contraseña: ")
    if clave == contrasena_correcta:
        acceso_concedido = True
        break
    print("Contraseña incorrecta.")

if acceso_concedido:
    print("Acceso concedido.")
else:
    print("Acceso bloqueado. Has agotado los 3 intentos.")
# 9. Registro de Nombres
# Crea un arreglo vacío. Pide al usuario que ingrese 5 nombres. Guárdalos en el arreglo y, al final, imprímelos en orden inverso al que fueron ingresados.
nombres = []
for _ in range(5):
    nombre = input("Ingresa un nombre: ")
    nombres.append(nombre)

print("Nombres en orden inverso:")
for nombre in reversed(nombres):
    print(nombre)

# 10. Promedio de Notas
# Solicita al usuario cuántas notas desea ingresar. Almacena cada nota en un arreglo. Al finalizar, calcula y muestra el promedio, la nota más alta y la más baja.
notas = []
cantidad_notas = int(input("¿Cuántas notas deseas ingresar? "))

for _ in range(cantidad_notas):
    nota = float(input("Ingresa una nota: "))
    notas.append(nota)

promedio = sum(notas) / len(notas)
nota_alta = max(notas)
nota_baja = min(notas)

print(f"Promedio: {promedio}")
print(f"Nota más alta: {nota_alta}")
print(f"Nota más baja: {nota_baja}")

# 11. Filtro de Arreglos
# Dado un arreglo de números generado por el usuario, crea un nuevo arreglo que contenga solo los números que sean mayores a 50. Muestra ambos arreglos.

cantidad = int(input("¿Cuántos números deseas ingresar? "))
numeros = []

for i in range(cantidad):
    num = float(input(f"Ingresa el número {i + 1}: "))
    numeros.append(num)

mayores_a_50 = [n for n in numeros if n > 50]

print("Arreglo original:", numeros)
print("Números mayores a 50:", mayores_a_50)

# 12. Buscador de Elementos
# Crea una lista de 10 ciudades. Pide al usuario que ingrese el nombre de una ciudad y el programa debe decir si la ciudad se encuentra en la lista y en qué índice (posición) está.
ciudades = [
    "Santiago", "Buenos Aires", "Lima", "Bogotá", "Madrid",
    "Tokio", "París", "Berlín", "Roma", "Lisboa"
]

buscada = input("Ingresa el nombre de una ciudad: ").strip()

# Búsqueda insensible a mayúsculas/minúsculas
indice_encontrado = -1
for i, ciudad in enumerate(ciudades):
    if ciudad.lower() == buscada.lower():
        indice_encontrado = i
        break

if indice_encontrado != -1:
    print(f"'{ciudades[indice_encontrado]}' está en la lista en el índice {indice_encontrado}.")
else:
    print(f"'{buscada}' no se encuentra en la lista.")
# IV. Retos de Lógica Combinada
# 13. Simulación de Inventario

# Crea dos arreglos: uno para nombres_productos y otro para precios. Permite al usuario ingresar 3 productos con sus precios. Luego, muestra una lista formateada: Producto: [Nombre] - Precio: $[Valor].

nombres_productos = []
precios = []

for i in range(3):
    nombre = input(f"Nombre del producto {i + 1}: ")
    precio = float(input(f"Precio de {nombre}: "))
    nombres_productos.append(nombre)
    precios.append(precio)

print("\n--- Inventario ---")
for nombre, precio in zip(nombres_productos, precios):
    print(f"Producto: {nombre} - Precio: ${precio:.2f}")


# 14. Generador de Lista de Compras

# Usa un bucle while para que el usuario agregue artículos a una lista de compras. El proceso termina cuando el usuario escribe "terminar". Al final, muestra la lista ordenada alfabéticamente.

lista_compras = []

while True:
    articulo = input('Agrega un artículo (o escribe "terminar" para finalizar): ').strip()
    if articulo.lower() == "terminar":
        break
    if articulo:
        lista_compras.append(articulo)

lista_ordenada = sorted(lista_compras, key=str.lower)

print("\n--- Lista de Compras Ordenada ---")
for item in lista_ordenada:
    print(f"- {item}")

# 15. Análisis de Temperaturas

# Solicita las temperaturas de los 7 días de la semana y guárdalas en un arreglo. Muestra:

# El promedio semanal.

# Cuántos días la temperatura fue superior a 25 grados.

# El día con la temperatura más baja (asumiendo que el índice 0 es Lunes).

dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
temperaturas = []

for dia in dias_semana:
    temp = float(input(f"Ingresa la temperatura del {dia}: "))
    temperaturas.append(temp)

promedio_semanal = sum(temperaturas) / len(temperaturas)
dias_sobre_25 = sum(1 for t in temperaturas if t > 25)
indice_min = temperaturas.index(min(temperaturas))
dia_mas_frio = dias_semana[indice_min]
temp_minima = temperaturas[indice_min]

print(f"\nPromedio semanal: {promedio_semanal:.2f}°C")
print(f"Días con temperatura superior a 25°C: {dias_sobre_25}")
print(f"Día con temperatura más baja: {dia_mas_frio} ({temp_minima}°C)")