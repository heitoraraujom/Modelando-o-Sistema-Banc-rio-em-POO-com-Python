# ===================== Funções =====================

def deposito(saldo, valor, extrato, /):
    """Depósito - argumentos somente posicionais"""
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
    else:
        print("Operação falhou! O valor informado é inválido.")
    return saldo, extrato

def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    """Saque - argumentos somente nomeados"""
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")
    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")
    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato, numero_saques

def exibir_extrato(saldo, /, *, extrato):
    """Extrato - argumentos mistos"""
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def criar_usuario(usuarios):
    """Cadastrar um novo usuário"""
    nome = input("Nome: ").strip()
    nascimento = input("Data de nascimento (dd/mm/aaaa): ").strip()
    cpf = input("CPF (somente números): ").strip()
    
    # Verifica se CPF já existe
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            print("Já existe um usuário com esse CPF!")
            return
    
    endereco = input("Endereço (logradouro, número - bairro - cidade/sigla estado): ").strip()
    
    usuarios.append({
        "nome": nome,
        "nascimento": nascimento,
        "cpf": cpf,
        "endereco": endereco
    })
    
    print("Usuário criado com sucesso!")

def criar_conta(agencia, numero_conta, usuarios, contas):
    """Criar uma nova conta vinculada a um usuário existente"""
    cpf = input("Informe o CPF do usuário: ").strip()
    usuario = None
    
    for u in usuarios:
        if u["cpf"] == cpf:
            usuario = u
            break
    
    if usuario is None:
        print("Usuário não encontrado, crie o usuário antes da conta!")
        return
    
    conta = {
        "agencia": agencia,
        "numero_conta": numero_conta,
        "usuario": usuario
    }
    
    contas.append(conta)
    print(f"Conta criada com sucesso! Número da conta: {numero_conta}")

# ===================== Programa principal =====================

usuarios = []
contas = []

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
AGENCIA = "0001"
numero_conta_sequencial = 1

menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[nu] Novo usuário
[nc] Nova conta
[q] Sair
=> """

while True:
    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = deposito(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = saque(
            saldo=saldo,
            valor=valor,
            extrato=extrato,
            limite=limite,
            numero_saques=numero_saques,
            limite_saques=LIMITE_SAQUES
        )

    elif opcao == "e":
        exibir_extrato(saldo, extrato=extrato)

    elif opcao == "nu":
        criar_usuario(usuarios)

    elif opcao == "nc":
        criar_conta(AGENCIA, numero_conta_sequencial, usuarios, contas)
        numero_conta_sequencial += 1

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")