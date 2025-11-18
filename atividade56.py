# Receba uma frase e mostre:
# Quantas letras possui (ignorando espaços).
# Quantas vezes a letra “a” aparece (maiúscula ou minúscula).
# Em que posição ocorre a primeira e a última letra “a”.

frase = input("digite uma frase: ")
f = frase.lower()
print("toatl de letras (sem espaço): "), len(frase.replace)((" ", " "))
print("quantidade de 'a':", f.count("a") )

if "a" in f:
    print("primeira posição de 'a':", f.find("a"))
    print("ultima posição de 'a':", f.find("a"))
else:
    print("a letra 'a' não aparece")