def calculadora():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    print("\nEscolha a operação:")
    print("1 - SOMA")
    print("2 - SUBTRAÇÃO")
    print("3 - MULTIPLICAÇÃO")
    print("4 - DIVISÃO")

    op = input("\nDigite o número da operação desejada: ")

    if op == "1":
        resultado = num1 + num2
        print(f"\nResultado: {num1} + {num2} = {resultado}")
    elif op == "2":
        resultado = num1 - num2
        print(f"\nResultado: {num1} - {num2} = {resultado}")
    elif op == "3":
        resultado = num1 * num2
        print(f"\nResultado: {num1} × {num2} = {resultado}")
    elif op == "4":
        if num2 == 0:
            print("\nErro: Divisão por zero não é permitida!")
        else:
            resultado = num1 / num2
            print(f"\nResultado: {num1} ÷ {num2} = {resultado}")
    else:
        print("\nOperação inválida!")

calculadora()
