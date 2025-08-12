menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:
    print(menu)
    opcao = input()

    if opcao == 'd': #depositar
        valor_deposito = float(input("Informe o valor do depósito: "))

        if(valor_deposito > 0):
            saldo += valor_deposito
            extrato += f"Depósito: R$ {valor_deposito:.2f}\n"
        else:
            print("Valor de depósito inválido")

    
    elif opcao == 's': #sacar
        
        if(numero_saques < 3):
            valor_saque = float(input("Informe o valor do saque: "))
            if(valor_saque <= 500 and valor_saque <= saldo):
                saldo -= valor_saque
                numero_saques += 1
                extrato += f"Saque: R$ {valor_saque:.2f}\n"
            else:
                print("Valor de saque excede o limite")
        else:
            print("Você excedeu o número de saques de hoje")
    
    elif opcao == 'e': #extrato
        print(extrato)
    elif opcao == 'q': #sair
        print("Até logo!")
        break
    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")