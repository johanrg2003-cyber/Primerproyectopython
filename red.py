print("\033c", end="")
nombreCompleto = "Johan Gonzalez"
print(nombreCompleto)
bienvenida = "Te damos la bienvenida a python"
print(bienvenida)
edad = 22
print(edad)
estatura = 1.70
print(estatura)
mayorDeEdad = True
print(mayorDeEdad)
print(type(nombreCompleto))
lista = [nombreCompleto, bienvenida, edad, estatura, mayorDeEdad]
print(lista[0])
# creando una lista se pueden modificar
lista = ["johan gonzalez", "te damos la bienvenida a python"]
# creando una tupla no se pueden modificar
tupla = ("johan gonzalez", "te damos la bienvenida a python")
# creando un conjunto (set)
conjunto = {"johan gonzalez", "te damos la bienvenida a python"}
print(f"hi {45 + 23}")

# en un conjunto no tienen un orden fijo son elementos que pueden cambiar de lugar
# lo que esta en un conjunto no tiene indice por lo que no puedes encontrar un elemento por su posicion
# en un conjunto no se pueden repetir elementos
# en un conjunto no se pueden modificar los elementos pero en una tupla tampoco se pueden modificar pero en un set si se pueden eliminar elementos
print(conjunto)
# creando un diccionario
# en un diccionario no se pone el numero de indice sino una clave que puede ser un string o un numero
diccionario = {"nombre": "johan gonzalez", "bienvenida": "te damos la bienvenida a python", "dato duplicado": "johan gonzalez"}
print(diccionario["nombre"])
# operadores aritmeticos
# suma 
suma = 5 + 5
# resta
resta = 10 - 5
# multiplicacion
multiplicacion = 10 * 5
# division - devuelve un dato float (flotante)
division = 4 / 2
# division entera
divisionEntera = 4 // 2
# modulo - devuelve el resto de la division
resto = 5 % 2
# potencia - realiza exponenciacion (**) 12**5 12 elevado a la 5ta potencia
potenciacion = 12 ** 5
# division baja - devuelve el entero de la division
divisionBaja = 4 // 2
print(suma)
print(resto)
# operadores de comparacion
# == es igual que
esIgualQue = 5 == 5
print(esIgualQue)
# != es diferente que
esDiferenteQue = 5 != 3
print(esDiferenteQue)
# > es mayor que
esMayorQue = 5 > 3
print(esMayorQue)
# < es menor que
esMenorQue = 3 < 5
print(esMenorQue)
# >= es mayor o igual que
esMayorOIgualQue = 5 >= 3
print(esMayorOIgualQue)
# <= es menor o igual que
esMenorOIgualQue = 3 <= 5
print(esMenorOIgualQue)
# condicionales 
# si la condicion es TRUE se ejecuta el bloque de codigo
# si la condicion es FALSE se salta el bloque de codigo o ejecuta un bloque de codigo alternativo
if edad >= 18:
    print("Eres mayor de edad y puedes acceder al contenido")
else:
    print("Eres menor de edad y no puedes acceder al contenido")
contraseña = "12345"
if contraseña == "12345":
    print("Contraseña correcta")
else:
    print("Contraseña incorrecta")
ingresoMensual = 5000
if ingresoMensual >= 10000:
    print("Estas bien en cualquier parte del mundo")
elif ingresoMensual >= 5000:
    print("Estas bien en tu pais")
else:
    print("Estas mal economicamente")   
calificacionMaxima = 100
calificacionObtenida= 100
calificacionAprobatoria = 70  
if calificacionObtenida >= calificacionMaxima:
    print("Aprobaste con exito con calificacion maxima")
elif calificacionObtenida < calificacionAprobatoria:
    print("No aprobaste, pero puedes intentarlo de nuevo")
elif calificacionObtenida > calificacionAprobatoria:
    print("Aprobaste, pero puedes mejorar")
# operaadores logicos
# and
resultado = True and True #devolver True
resultado2 = False and True #devolver False
resultado3 = True and False #devolver False
resultado4 = False and False #devolver False
# or
resultado5 = True or True #devolver True
resultado6 = False or True #devolver True
resultado7 = True or False #devolver True
resultado8 = False or False #devolver False
# not
resultado9 = not True #devolver False
resultado10 = not False #devolver True
print(resultado10)
resultado11 = 5 > 3
print(resultado11)
# metodos de cadenas - string methods funciones que utilizamos aplicadas a un objeto
# una lista es un objeto
# nombre de la funcion (ingresamos valores)
cadena1 = "soy el johan gonzalez"
cadena2 = "bienvenido a python"
# dir devuelve la lista de atributos del objeto pasado
print(dir(cadena1))
# upper convierte a mayusculas
resultado12 = cadena1.upper()
print(resultado12)
# lower convierte a minusculas
resultado13 = cadena2.lower()
print(resultado13)
# capitalize convierte la primera letra en mayuscula
resultado14 = cadena1.capitalize()
print(resultado14)
# find metodo encuentra la primera aparacion del valor especificado, sino devuelve a 1
resultado15 = cadena1.find("gonzalez")
print(resultado15)
# index metodo encuentra la primera aparacion del valor especificado, sino devuelve una excepcion o error
resultado16 = cadena2.index("python")
print(resultado16)
# isnumeric devuelve True si todos los caracteres son numericos
# isalpha devuelve True si todos los caracteres son alfabeticos
# count devuelve el numero de ocurrencias de una subcadena en la cadena dada
# len cuenta los caracteres de una cadena o los elementos de una lista
# endswith verifica si una cadena termina con un valor especificado
# startswith verifica si una cadena empieza con un valor especificado
# replace reemplaza un valor con otro
# split separa por el parametro dado