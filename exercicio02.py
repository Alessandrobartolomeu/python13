
numero = -1

while numero < 0:
    try:
     numero = int(input("Digite um numero positivo: "))
    except ValueError:
       print("ERRO! você deve diigitar um numero inteiro")
    if numero < 0:
        print("Numero invalido! Digite um numero positivo.")

print(f"numero cadastrada: {numero}")