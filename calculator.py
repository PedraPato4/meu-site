def calculadora():
  while True:
    num1 = float(input("Digite o primeiro número: "))
    op = input("Digite o operador mtemático: ")
    num2 = float(input("Digite o segundo número: "))

    if op == '+':
        resultado = num1 + num2
        print(f"{num1} {op} {num2} = {resultado}")

    elif op == '-':
        resultado = num1 - num2
        print(f"{num1} {op} {num2} = {resultado}")

    elif op == '/':
        resultado = num1 / num2
        print(f"{num1} {op} {num2} = {resultado}")

    elif op == '*':
        resultado = num1 * num2
        print(f"{num1} {op} {num2} = {resultado}")

    elif op == "**":
       resultado = num1 ** num2
       print(f"{num1} {op} {num2} = {resultado}")

    else:
        print("Por favor, digite um operador válido.")
    break
calculadora()
    





