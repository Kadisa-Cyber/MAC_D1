def compararNumeroPar(numero):
    if numero % 2 == 0:
        print("O número é par!")
    else: 
        print("O número é impar!")

while True:
    numero = int(input("Digite um número qualquer: \n"))
    msg = compararNumeroPar(numero)

    opc = int(input("Deseja comparar outro número? \n " \
    "Digite \n"  \
    "1- Sim \n" \
    "2- Não \n"))

    if opc == 2:
        print("Muito obrigado por usar o programa!")
        break;
    