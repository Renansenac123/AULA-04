print("Algoritimo de Rotina")
print("1 - Par ou Ímpar")
print("2 - Verificar o Maior")
print("3 - Calcular o Dobro")
op = input("escolha uma opção: ")
match op:
    case "1":
        print("1 - Par ou Ímpar")
        numero = int(input("Número "))
        if numero %2==0:
            print(f"{numero} é par.")
        else:
            print(f"{numero} é ímpar.")
    case "2":
        print("2 - Verificar o Maior")
        numero1 = int(input("1º Número"))
        numero2 = int(input("2º Número"))
        if numero1 > numero2:
            print(f"{numero1} é Maior que {numero2}")
        elif numero1 < numero2:
            print(f"{numero2} é Maior que {numero1}")
    case "3":
        print("3 - Calcular o Dobro")
        numero = int(input("Número "))
        print(f"{numero} * 2 = {numero*2:.2f}")
    case _:
        print("Opção Inválida")