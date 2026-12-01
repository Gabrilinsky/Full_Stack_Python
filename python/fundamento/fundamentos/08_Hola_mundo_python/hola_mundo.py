# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
# (tu código aquí)


print("Hola, Mundo")

# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
# (tu código aquí)
print("Hola", nombre)

# b) Usando +
# (tu código aquí)
print( "Hola, " + nombre)



# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
# (tu código aquí)

print("Hola", numero)

# b) Usando +
# (tu código aquí)
# BONUS: Corrige el error con conversión de tipos si aparece.




# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
# (tu código aquí)
print("me encanta comer {} e {}".format, comida2)

# b) Con f-string
# (tu código aquí)
print(f"Me encanta a comer {comida1} e {comida2}")



# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# (tu código aquí)
comidafav = "Lasaña"
print(f"ME ENCANTA COMER {comida1.upper()} Y {comida2.upper()}")

#Desafio extra:
# Crear una lista con las letras separadas de la palabra 
# "Parangaricultirimicuaro"
# Crear  4 variables con palabras utilizando las letras
# De estalista. (utilizando posiciones)
#Uniendolas en una frase final

letras = list("Parangaricultirimicuaro")
print(letras)
palabra1 = letras[15] + letras[1] + letras[13] + letras[8] + letras[21]
palabra2 = letras[15] + letras[8] + letras[2] + letras[1]
palabra3 = letras[11] + letras[10]
palabra4 = letras[13] + letras[8] + letras[21]
print(palabra1, palabra2, palabra3, palabra4)

palabra1 =letras[2].upper() + letras[21]
print(palabra1)

palabra2 = letras[9].upper() + letras[21] + letras[2] + letras[11] + letras[1]+ letras[7]
print(palabra2)

palabra3 = letras[0] + letras[1] + letras[5] + letras[3]
print(palabra3)

palabra4 = letras[1].upper() + letras[10] + letras[3]
print(palabra4)