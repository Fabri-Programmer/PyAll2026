#Funciones integradas 
"""
a = len("misael")
b = abs(-10) #valor absoluto
c = str(10) #Convertir valor de int a str


print(a)
print(b)
print(c)#/


q = int(input("Digite valor 1: "))
w = int(input("Digite valor 2: "))
r = int(input("Digite valor 3: "))

resultado = (q**3 * (w**2 - 2*q*r))/(2*w)
print(resultado)
"""

#Determinar una operacion con operadores logicos
"""
a = int(input("Ingresa valor: "))
b = int(input("Ingresa valor: "))

#And compara si ambos valores son verdaderos dara true
#Or basta con que sea 1 verdadero sera tru
resultado = ((3+5*8)<3 and ((-6/3*4)+2<2) or(a>b))
print(resultado)

"""



##Intercambiar el valor de 2 variables
""""
a = int(input("Ingresa valor a: "))
b = int(input("Ingresa valor b: "))

h = str(input("Quieres cambiar el valor: "))
if(h == "si"):
    c = int(input("Ingresa valor nuevo1: "))
    d = int(input("Ingresa valor nuevo2: "))
    a == c
    b == d
    print(f"El valor de : {a} fue sustituido por: {c}")
    print(f"El valor de : {b} fue sustituido por: {d}")
else:
    print("Esta bien saludos")
"""

""""
a = str(input("Ingresa tu nombre: "))
cambio = str(input("Quieres cambiar tu nombre: "))
if(cambio == "si"):
     b = str(input("Ingresa nuevo nombre: "))
     a == b
     print(f"El cambio fue realizado del nombre: {a} al nombre: {b}")
else:
     print("No hubo cambio")

"""
"""
#OTRA MANERA DE CAMBIARLO
 
a =  input("valor a: ")
b =  input("valor b: ")

a,b = b,a
print("valor cambiado de a es: "+a)
print("valor cambiado de b es: "+b)

"""
"""
#importar metodo


import math

radio = float(input("Ingresa valor: "))
area = math.pi * radio**2
longi = 2 * math.pi * radio

print(f"valor del area: {area}")
print(f"valor de longitud: {longi}")
"""

"""
#PORCENTAJES

precio = float(input("Ingrese valor del producto: "))
Descuento = precio * 0.15
precio_T = precio - Descuento
print(f"El valor te tendras que pagar es: {precio_T} ")
     
"""



"""
a = int(input("Ingresa numero 1: "))
b = int(input("Ingresa numero 2: "))

if a % 2 ==0 and b % 2 == 0:
    print("Ambos numeros son pares")
elif a % 2 ==0 or b % 2 == 0:
    print("Uno de ellos son pares")
else:
    print("ninguno es par")

a = int(input("Ingresa numero 1: "))
b = int(input("Ingresa numero 2: "))

if a%2 == 0 and b%2 == 0:
    print("ambos son pares")
elif b % 2 == 0:
    print("el segundo es par")
elif a%2 == 0:
    print("el primero es par")
else:
    print("ninguno es par")

"""
"""
a = int(input("Ingresa valor a: "))
b = int(input("Ingresa valor b: "))
c = int(input("Ingresa valor c: "))

if(a>b and a>c):
    print("A es mayor")
elif(b>a and b>c):
    print("B es mayor")
elif(c>a and c>b):
    print("C es mayor")
"""


"""
Digite = input("Ingresa una vocal: ").lower()

if(Digite == "a" or Digite == "e" or Digite == "i" or Digite == "o" or Digite == "u"):
    print(f"si es una vocal la letra: {Digite}")
else:
    print("no es vocal")
"""

"""
"""
"""
print("Operaciones: ")
print("Suma")
print("Resta")
print("Divison")
print("multiplicacion")
operacion = input("Ingrese que operacion le gustaria realizar: ").lower()
a1 = int(input("ingrese a1: "))
a2 = int(input("ingrese a2: "))



if operacion == "suma":
    total = (a1 + a2)
    print(f"la suma es : {total}")
elif operacion == "resta":
    total = (a1 - a2)
    print(f"la resta es : {total}")
elif operacion == "division":
    total = (a1/a2)
    print(f"la division es: {total}")
elif operacion == "multiplicacion":
    total = (a1*a2)
    print(f"la multiplicacion es: {total}")
else:
    print("No ingresaste ningun tipo de operacion")
"""



""""

Saldo = int(1000)


Ingresar = str(input("Que operacion te gustaria realizar: "))
if(Ingresar == "I"):
    Ingresar= int(input("Cuanto dinero quieres ingresar: "))
    Saldo += Ingresar
    print(Saldo)
elif(Ingresar == "R"):
    I_R = int(input("Cuanto dinero quieres retirar: "))
    Saldo -= I_R
    print(Saldo)
elif(Ingresar == "M"):
    Mostrar = Saldo
    print(f"El valor es: {Mostrar}")
elif(Ingresar == "S"):
    print("Gracias por utilizarme")
else:
    print("no existe numero")

"""
    

#Listas
#Se le puede agregar diferentes tipos de datos simultaneos 
#D_Sem = ["Lunes","martes","miercoles","juevez","viernes","sabado","Domingo",50,10.6,True]
#print(D_Sem)

#meotodos de lista
#print()

#listas

""""
lista = [1,2,4,5]
lista.append(6) #Sirve para agregar un elemento al final de la lista
lista.extend([7,8,9]) #Sirve para agregar varios elementos al final de la lista
lista.insert(2,3) #Sirve para insertar un valor en determinado lugar de la lista
lista.reverse() #Ordena la lista reversamente
lista.sort() #Ordena la lista ascendente
lista.sort(reverse=True) # los ordena al contrario
print(3 in lista) # Para saber si existe en la lista

print(lista)

lista2 = [1,1,1,23,3,2,4,3,3]

lista2.pop() #Elimina el ultimo elemento
lista2.remove(23) #Elimina un elemento del indice de tu lista
print(lista2)
print(lista2.count(1)) #Para buscar cuantos elementos repetidos hay en una lista
"""
""""

#Tuplas
#Tipo lista pero que no se puede modificar los valores, tampoco agregar, ni eliminar

tupla = ("Hola",2,3.4,True)
Lista = list(tupla) 
Lista.append(False)
print(Lista)

#No se le puede repetir el mismo valor dentro del conjunto, al agregar se agrega donde sea los valores

Conjuntos = set()

Conjuntos = {"Hola",2,3,4,5,2.56,"Haber"}
Conjuntos.add("fabri")
Conjuntos.add(9)
Conjuntos.discard("Hola")
Conjuntos.clear()
Conjuntos.add("finish")
print(Conjuntos)


a ={1,2,3}
b ={3,4,5}

#c= a | b #suma de valores unicos
#c= a-b #elementos que pertecen a la letra a
#c= b-a #elementos que pertecen a la letra b
#c = a&b #Muestra la interseccion
#c = a^b #Muestra los numeros que estan fuera de la interseccion

#a.issubset(c) subconjunto
#c.issuperset(a) superset

c= {1,2,3,4,5}



print(c.issuperset(a))

"""



##Diccionario


##Tiene clave:valor , al momento de llamar a la clave te mostrara el valor que contiene
##el valor puede ser modificadoy tambien agregar como eliminar

Diccionario = {"Fabri":["Es negro",21,"Corre"],"Miguel":"Es hombre","La negra":"No se baña"}

Diccionario["Miguel"] = 1 #cambiar
Diccionario["Misael"] = 7 #agregar
del(Diccionario["La negra"]) #eliminar



print(Diccionario.get("ricardo","No se encontro el valor dentro de tu dicc"))#Solo si el valor no se encuentra te imprime el mensaje
print(Diccionario.keys())
print(Diccionario.values())
print(Diccionario.items())







#Semana_4_Profe
"""
lista = [1,2,3,4,5]
n = int(input("Ingresa numero: "))
for x in lista:
    if x == n:
        print("Encontrado")
    else:
        print("No encontrado")
"""




    











