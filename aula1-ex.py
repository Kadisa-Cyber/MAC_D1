"""
Exemplo de exercicio de maior número 
Aula 06/03/2026

"""

num1 = int(input("Digite um número: \n"))
num2 = int(input("Digite outro número: \n"))

if num1 - num2 > 0:
    print(f"O maior número é: {num1}")
elif num2 - num1 > 0:
    print(f"O maior número é {num2}")
else:
    print("Os dois números são iguais")