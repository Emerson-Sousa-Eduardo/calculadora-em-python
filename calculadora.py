# Calculadora em Python #

# Funções da calculadora #

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: Divisão por zero não é permitida."
    return a / b


print("Bem-vindo à Calculadora em Python!")

# Opções de cálculos #

while True:
    print("\nSelecione a operação:")
    print("1. Somar")
    print("2. Subtrair")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Sair")

# Tratativa de erro caso o usuário insira letras(Strings) #

    try:
        operacao = int(input("Digite a opção desejada (1/2/3/4/5): "))
    except ValueError:
        print("Digite apenas números.")
        continue

# Encerramento do programa caso o usuário escolha a opção 5 #

    if operacao == 5:
        print("Obrigado por usar a calculadora. Até logo!")
        break

# tratativa de erro caso o usuário insira um número diferente das opções disponíveis #

    if operacao not in [1, 2, 3, 4]:
        print("Opção inválida.")
        continue

# tratativa de erro caso o usuário insira letras(Strings) ao invés de números para os cálculos #

    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Por favor, digite apenas números.")
        continue

# Opção Soma #

    if operacao == 1:
        print("Opção selecionada: Somar")
        print(f"Resultado: {num1} + {num2} = {somar(num1, num2)}")

# Opção Subtrair #

    elif operacao == 2:
        print("Opção selecionada: Subtrair")
        print(f"Resultado: {num1} - {num2} = {subtrair(num1, num2)}")

# Opção Multiplicar #

    elif operacao == 3:
        print("Opção selecionada: Multiplicar")
        print(f"Resultado: {num1} * {num2} = {multiplicar(num1, num2)}")

# Opção Dividir #

    elif operacao == 4:
        print("Opção selecionada: Dividir")
        print(f"Resultado: {num1} / {num2} = {dividir(num1, num2)}")

# Opção para o usuário escolher se deseja realizar outra operação ou encerrar o programa #

    continuar = input("Deseja realizar outra operação? (s/n): ").lower()

    if continuar == "s":
        continue
    elif continuar == "n":
        print("Obrigado por usar a calculadora. Até logo!")
        break
    
    # Tratativa de erro caso o usuário insira uma resposta diferente de "s" ou "n" para continuar ou encerrar o programa #

    else:
        print("Resposta inválida. Encerrando o programa.")
        break

    # Fim do programa 