tupla = ("zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove", "vinte")

while True:
    n = int(input("Digite um número de 0 a 20: "))
    if n<0 or n>20:
        print("Número inválido! Por favor tente novamente!")
    else:
        break

print("Você digitou o número",tupla[n] + ".")


        
