#faltaban los ":" a la variable sumar
def sumar(a, b):
    return a + b

#la variable "c" no estaba definida 
def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

for i in range(3):
    print("Operacion numero:", i)

#faltaba el "int" para identificar que la variable será un numero 
numero1 = (int(input("Ingrese el primer numero: ")))
numero2 = (int(input("Ingrese el segundo numero: ")))

print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

#Agregamos el int
opcion = (int(input("Seleccione una opcion: ")))

if opcion == 1:
    resultado = sumar(numero1, numero2)
    print("Resultado:", resultado)

#Faltaba los dos "==", ya que no estamos definiendo una variable
elif opcion == "2":
    resultado = restar(numero1, numero2)
    print("Resultado:", resultado)

elif opcion == "3":
    resultado = multiplicar(numero1, numero2)
    print("Resultado", resultado)

elif opcion == "4":
    if numero2 == 0:
        resultado = dividir(numero1, numero2)
        print("Resultado:", resultado)
    else:
        print("No se puede dividir entre cero")

#faltaban los ":" al else
else:
    print("Opcion invalida")

#Spam del mensaje final
print("Gracias por usar la calculadora")



#Adivinar el numero del 1 al 100
import random

#se da intrucciones del juego
print("¡Bienvenido al juego 'Adivina el número'!")
print("Intenta adivinar un número entre 1 y 100.")

#numero random del 1 al 100
secret = random.randint(1, 100)  
attempt = 0 

#se guarda el numero escogido del usuario(error: se debia añadir el "int" para verificar que el input es un numero)
while True:
    user_guess = (int(input("Introduzca su número:"))) 
    attempt += 1

#si adivina el usuario aumenta en un punto (error: la variable estaba mal escrita)
    if user_guess == secret:
        print("¡Felicitaciones, adivinaste el número!")
        break
    elif user_guess > secret:  
        print("Su número es mayor que el objetivo.")
        print("Puntaje:",attempt)
    elif user_guess < secret:  
        print("Su número es inferior al objetivo.")
        print("Puntaje:",attempt)
