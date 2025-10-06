x = input("Digite seu nome: ")
espaco = x.strip()
conv = espaco.upper()

enc = conv.find("SILVA")

if enc!=-1:
    print("True")
else:
    print("False")