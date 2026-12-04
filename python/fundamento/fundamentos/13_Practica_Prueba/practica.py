# 1
# Mensaje inicial
nombre = "Alex"
print("Hola", nombre)




# 2
if 8 > 3:
    print("8 es mayor que 3")




# 3
edad = 18


if edad == 18:
    print("Tienes 18 años")




# 4
a = 8
b = 2.5
c = "8"
d = True
e = complex(3)


print(a, b, c, d, e)




# 5
import random


n = random.randint(5, 10)
dia = random.choice(["lunes", "viernes"])


print(n)
print(dia)




# 6
for n in range(1, 4):
    print(n)




# 7
nota = float(input("Nota: "))
print("Tu nota es:", nota)




# 8
print(int(7.9), float(3), type("5"))




# 9
nombre = "Alex"
edad = 18


print(f"Hola {nombre} {edad}")
print("Hola {} {}".format(nombre, edad))
print("Hola %s %d" % (nombre, edad))




# 10
texto = "PYTHON web"
print(texto.lower().replace("web", "3").upper())




# 11
palabra = "banana"
print(palabra.count("a"), palabra.find("na"), palabra[0])




# 12
print("A12".isalnum(), "ABC".isalpha(), "123".isdigit(), "ABC".islower(), "ABC".isupper())




# 13
datos = [4, 8, 12]
datos[1] = 10
datos.append(20)
datos.pop(0)


print(datos)




# 14
matriz = [[2, 4, 6], [7, 8, 9]]
print(matriz[1][2])




# 15
a = [1, 2] * 2 + [3]
print(a[1:4])




# 16
t = (2, 4)
t = t + (6,)
print(t)




# 17
p = {"nombre": "Sol", "edad": 16}
print("edad" in p, p.get("curso", "Sin curso"), len(p))




# 18
p = {"nombre": "Sol", "edad": 16}
print(p.items())




# 19
a = {"x": 1}
b = a.copy()
b.update({"x": 2})
a.clear()
print(len(a), b["x"])




# 20
edad = 18
inscrito = False
print(edad >= 18 and not inscrito)




# 21
a = float(input("Primera nota: "))
b = float(input("Segunda nota: "))
promedio = (a + b) / 2


if promedio >= 6:
    print("Sobresaliente")
elif promedio >= 4:
    print(f"Aprobado: {promedio}")
else:
    print("Reprobado")




# 22
archivo = "Informe FINAL.PY".lower()
partes = archivo.split(" ")
nombre = "_".join(partes)


if nombre.endswith(".py"):
    print(nombre)
else:
    print("Inválido")




# 23
nombres = ["Ana", "Luis", "Eva"]
nombres.reverse()


if nombres.index("Ana") == 2:
    print(nombres[0])
else:
    print("Ana")




# 24
t = (9, 3, 6)
a = [9, 3, 6]
b = sorted(a)
a.sort(reverse=True)


if sum(t) == 18 and max(t) - min(t) == 6:
    print(b[0], a[0], t[:2])
else:
    print("Error")




# 25
codigo = "AB12"


if len(codigo) == 4 and codigo.isalnum() and not codigo.isalpha():
    print("Válido")
elif codigo.isdigit() or codigo.islower():
    print("Revisar")
else:
    print("Inválido")




# 26
usuarios = {"u1": {"edad": 18, "cursos": ["Python", "Web"]}}
u = usuarios["u1"]


if u["edad"] >= 18 and "Python" in u["cursos"]:
    print(u["cursos"][1])
else:
    print("Sin acceso")




# 27
stock = {"a": 2, "b": 4, "c": 1}
x = stock.pop("b")
del stock["c"]


if "b" not in stock and x == 4:
    print(len(stock))
else:
    print(0)




# 28
n = 25


if n > 10:
    print("A")


if n > 20:
    print("B")
elif n > 5:
    print("C")
else:
    print("D")




# 29
edad = 18


if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")




# 30
codigo = "PY2026"


if codigo == "PY2026":
    print("Correcto")
else:
    print("Incorrecto")




# 31
nota = float(input("Nota: "))


if nota >= 4.0:
    print("Aprobado")
else:
    print("Reprobado")




# 32
niveles = ("básico", "medio")
niveles = (niveles[0], "avanzado")


if niveles[1] == "avanzado":
    print(niveles)




# 33
cantidad = 3


if cantidad > 0:
    print("Productos: " + str(cantidad))
else:
    print("Sin productos")




# 34
a = float(input("Nota 1: "))
b = float(input("Nota 2: "))


notas = []
notas.append(a)
notas.append(b)


prom = (notas[0] + notas[1]) / len(notas)


if prom >= 4:
    print("Aprobado")
else:
    print("Reprobado")




# 35
archivo = input("Archivo: ").lower()
if archivo.endswith(".py") and len(archivo) > 3:
    print("Archivo Python")
else:
    print("Archivo inválido")




# 36
tienda = {"productos": ["pan", "leche", "arroz"]}
p = input("Producto: ").lower()
productos = tienda["productos"]


if p in productos:
    pos = productos.index(p)
    print(f"Posición: {pos}")
else:
    print("No disponible")




# 37
stock = {"pan": 5, "leche": 3}
p = input("Producto: ").lower()
c = input("Cantidad a agregar: ")


if p in stock and c.isdigit():
    cantidad = int(c)
    actual = stock.get(p)
    stock.update({p: actual + cantidad})
    print(stock[p])
else:
    print("Dato inválido")




# 38
nombre = input("Nombre del estudiante: ")


nota1 = float(input("Primera nota: "))
nota2 = float(input("Segunda nota: "))
nota3 = float(input("Tercera nota: "))


notas = [nota1, nota2, nota3]


if min(notas) < 1.0 or max(notas) > 7.0:
    print("Los datos no son válidos")
else:
    promedio = sum(notas) / len(notas)
    mayor = max(notas)
    menor = min(notas)


    if promedio >= 6.0:
        clasificacion = "Sobresaliente"
    elif promedio >= 4.0:
        clasificacion = "Aprobado"
    else:
        clasificacion = "Reprobado"


    print(f"Estudiante: {nombre}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Nota mayor: {mayor}")
    print(f"Nota menor: {menor}")
    print(f"Clasificación: {clasificacion}")




# 39
catalogo = {
    "cuaderno": 2000,
    "lapiz": 1000,
    "mochila": 15000
}


cliente = input("Nombre del cliente: ").strip().title()
producto = input("Producto: ").lower().strip()
cantidad = input("Cantidad: ").strip()


if producto not in catalogo:
    print("Error: producto inexistente")
elif not cantidad.isdigit() or int(cantidad) <= 0:
    print("Error: cantidad inválida")
else:
    cantidad = int(cantidad)


    subtotal = catalogo[producto] * cantidad


    if subtotal >= 30000:
        descuento = subtotal * 0.15
    elif subtotal >= 15000:
        descuento = subtotal * 0.10
    else:
        descuento = 0


    total = subtotal - descuento


    print(f"Cliente: {cliente}")
    print(f"Producto: {producto}")
    print(f"Cantidad: {cantidad}")
    print(f"Subtotal: ${subtotal}")
    print(f"Descuento: ${descuento:.0f}")
    print(f"Total: ${total:.0f}")




# 40
nombre = input("Nombre: ")
edad = int(input("Edad: "))
categoria = input("Categoría: ").lower()
inscripcion = input("Inscripción (si/no): ").lower()
codigo = input("Código: ")


categorias = ("estudiante", "expositor")


usuario = {
    "nombre": nombre,
    "edad": edad,
    "categoria": categoria,
    "inscripcion": inscripcion,
    "codigo": codigo
}


if usuario["edad"] < 15 or usuario["edad"] > 99:
    print("Error: edad no válida")


elif usuario["categoria"] not in categorias:
    print("Error: categoría no permitida")


elif usuario["inscripcion"] != "si":
    print("Error: inscripción no válida")


elif len(usuario["codigo"]) != 6 or not usuario["codigo"].isalnum() or usuario["codigo"][:2] != "LV":
    print("Error: código no válido")


else:
    print(f"Acceso autorizado: {usuario['nombre']}")