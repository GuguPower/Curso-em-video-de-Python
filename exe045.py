from random import randint

print("Suas opções:")
print("[ 0 ] PEDRA")
print("[ 1 ] PAPEL")
print("[ 2 ] TESOURA")

maq = randint(0, 2)

op = int(input("Digite a sua opção: "))

if maq == op:
    print("EMPATE!")
elif maq == 0 and op == 1:
    print("VOCÊ escolheu papel e a MÁQUINA pedra, VOCÊ GANHOU!")
elif maq == 0 and op == 2:
    print("VOCÊ escolheu tesoura e a MÁQUINA pedra, VOCÊ PERDEU!")
elif maq == 1 and op == 2:
    print("VOCÊ escolheu tesoura e a MÁQUINA papel, VOCÊ GANHOU!")
elif maq == 1 and op == 0:
    print("VOCÊ escolheu pedra e a MÁQUINA papel, VOCÊ PERDEU!")
elif maq == 2 and op == 1:
    print("VOCÊ escolheu papel e a MÁQUINA tesoura, VOCÊ PERDEU!")
elif maq == 2 and op == 0:
    print("VOCÊ escolheu pedra e a MÁQUINA tesoura, VOCÊ GANHOU!")
else:
    print("Opção inválida! Escolha entre 0, 1 ou 2.")

