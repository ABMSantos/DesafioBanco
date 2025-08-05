saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:
    print("""
    ===== BANCO RP MOBI =====
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair
    """)
    
    opcao = input("Escolha uma opção: ").lower()

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
            print("✅ Depósito realizado com sucesso!")
        else:
            print("⚠️ Valor inválido! Não é possível depositar valores negativos ou zero.")

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite
        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print("❌ Operação falhou! Você não tem saldo suficiente.")
        elif excedeu_limite:
            print("❌ Operação falhou! O valor do saque excede o limite de R$500.")
        elif excedeu_saques:
            print("❌ Operação falhou! Número máximo de saques atingido.")
        elif valor > 0:
            saldo -= valor
            extrato += f"Saque:    R$ {valor:.2f}\n"
            numero_saques += 1
            print("✅ Saque realizado com sucesso!")
        else:
            print("⚠️ Valor inválido! Informe um valor positivo para saque.")

    elif opcao == "e":
        print("\n===== EXTRATO =====")
        print("Sem movimentações." if extrato == "" else extrato)
        print(f"\nSaldo atual: R$ {saldo:.2f}")
        print("====================")

    elif opcao == "q":
        print("Obrigado por usar o Banco ABM! 👋 ")
        break

    else:
        print("❌ Operação inválida. Selecione uma opção válida.")