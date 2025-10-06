n = int(input("Digite um número inteiro: "))

print("Escolha uma das bases para conversão:")
print("[ 1 ] converter para BINÁRIO")
print("[ 2 ] converter para OCTAL")
print("[ 3 ] converter para HEXADECIMAL")
x = int(input("Sua opção: "))

if x==1:
    print("O número em binário é:",bin(n)[2:])
elif x==2:
    print("O número em octal é:",oct(n)[2:])
elif x==3:
    print("O número em hexadecimal é:",hex(n)[2:].upper())
else:
    print("Opção não definida!")