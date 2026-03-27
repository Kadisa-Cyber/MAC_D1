import random

numeroGerado = random.randint(1,100)


def compararNumero(numero, numeroGerado):
    if numero < numeroGerado:
        return "O número é maior!"
    elif (numero > numeroGerado):
        return "O número é menor!"
    else:
        return "Você acertou!"
    
while True:
    numero = int(input("Escolha um numero de 1 a 100: \n"))

    msg = compararNumero(numero, numeroGerado)

    print(msg)

    if msg == "Você acertou!":
        break;


