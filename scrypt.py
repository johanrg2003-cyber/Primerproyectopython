print("\033c", end="")
saludo = "hola mundo"
miNombre = "johan rios gonzalez"
#print(saludo+" "+miNombre)
anodeNacimiento = 2003
edad = 22
#print(saludo+" "+miNombre+" ",anodeNacimiento," ",edad ," y estas en el año" ,(anodeNacimiento+edad))
arreglodeStrings = [saludo, miNombre, anodeNacimiento, edad, 69, 420]
y = arreglodeStrings
#print(arreglodeStrings)
# for x in y: 
#     print(arreglodeStrings)
# for x in range(4):
#     print(arreglodeStrings[x], x)
longitudArreglo = len(arreglodeStrings)
for x in range(longitudArreglo):
    if x == 2:
        print(arreglodeStrings[x], x)
    else:
        print(arreglodeStrings)

       
        

