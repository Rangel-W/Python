def main ():

    op = str(input("Digite a operacao necessaria: 1 = soma, 2 = subtracao, 3 multiplicacao, 4 = divisao, 5 = potencia, 6 = raiz." ))
    a = int(input("Digite o primeiro numero."))
    b = int(input("Digite o segundo numero."))
    
    if op == "1":
        a = a+b
        print(F"O resultado da soma é: {a}.")

    elif op == "2":
        a = a-b
        print(F"O resultado da subtracao é: {a}.")

    elif op == "3":
        a = a*b
        print(F"O resultado da multiplicacao é: {a}.")

    elif op == "4":
        a = a/b
        print(F"O resultado da divisao é: {a}")

    elif op == "5":
        a = a**b
        print(F"O resultado da potencia é: {a}")

    elif op == "6":
        a = a**(1/b)
        print(F"O resultado da raiz é: {a}")

    else :
        print(f"Operacao inválida, tente outro número!")
    return 0

if __name__ == "__main__":
    main()