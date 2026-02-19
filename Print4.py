print("="*30)
print("Fundamentos para print")
print("="*30)
N="Lázaro Cárdenas \n"
Edad=18
Estatura=1.75
print(N,Edad,Estatura)
x=float(input("valor de x = "))
a1=x
a2=x*x
a3=a1*a2
a4=x/3
print("Resultados: \n",N,Edad,Estatura)
print("{0:5.2f}|{1:6.3f}|{2:8.4f}|{3:10.5f}".format(a1,a2,a3,a4))
# función disponible a partir de la versio 3.6 de python:
print("\n Alternativa reducida: \n")
print(f"{a1:5.2f}|{a2:6.3f}|{a3:8.4f}|{a4:10.5f}")

#Fundamentos para print: La lógica del proceso es imprimir datos para el usuario
#seguido de ello, el programa solicita asignarle un valor a la variable x
#una vez obtenido el valor de x, se ejecutan 4 calculos aritmeticos y se imprime el resultado 