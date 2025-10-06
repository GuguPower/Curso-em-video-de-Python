from random import randint

pc = randint(1,10)
jogada = int(input("Digite um número de 1 a 10: "))

while pc!=jogada:
    jogada = int(input(f"Erouuuuuuuuuuuuu, o computador jogou {pc} e você jogou {jogada} tente novamente: "))
    pc = randint(1,10)

print("Parabéns, você e o computador jogaram ",jogada)