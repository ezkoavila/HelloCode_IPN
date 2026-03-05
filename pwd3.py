#Autor: Ulises Avila Guevara
#Objetivo: Aplicación de cadenas if /else
#Problema: Definir y proteger el programa con una contraseña
#Sí la contraseña esta bien, calcular el seno y el coseno de un angulo

import math 
pwd="ESIME"
clave=input("\nintroduce la clave: ")
if (clave!=pwd):
    print("Error clave importada")
else:
    angulo=int(input("intoduce angulo: "))
    rad=angulo*math.pi/180
    sen=math.sin(rad)
    cos=math.cos(rad)
    print("\nÁngulo:", angulo, "\nRadianes:", rad, "\nSeno:", sen, "\nCoseno:", cos)
    