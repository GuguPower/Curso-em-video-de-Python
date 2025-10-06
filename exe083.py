def validar_expressao(exp):
    try:
        eval(exp)
        print("Expressão válida!")
        return True
    except (SyntaxError, NameError):
        print("Expressão inválida!")
        return False

# Testando a função
expressao = input("Digite uma expressão matemática: ")
validar_expressao(expressao)

