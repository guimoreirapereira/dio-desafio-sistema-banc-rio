


def sacar(saldo="saldo", valor="valor", extrato="extrato", limite="limite", numero_saques="numero_saques", limite_saques="limite_saques"):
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

            return saldo, extrato

        else:
            print("Operação falhou! O valor informado é inválido.")

    

def depositar(saldo, valor, extrato):

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
            return saldo, extrato
        else:
            print("Operação falhou! O valor informado é inválido.")
    

def visualizar_extrato(saldo,/,extrato="extrato"):
        print("\n================ EXTRATO ================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("==========================================")


def pesquisar_pessoa(usuarios,cpf):

     for usuario in usuarios:
        if usuario["cpf"] == cpf:
             return usuario
        
            
def criar_usuario(usuarios, cpf, num_conta_inicial):

    if(pesquisar_pessoa(usuarios, cpf) is None):
        print("Não encontramos seu registro no banco. Informe seus dados abaixo para cadastro:")
        nome = input("Informe seu nome: ")
        data_nascimento = input("Informe sua data de nascimento: ")
        #endereco = input("Informe seu endereço: ")
        usuarios.append({"cpf": cpf,"nome":nome, "data_nascimento":data_nascimento, "contas":[criar_conta_bancaria(num_conta_inicial)]})
        #usuarios[-1]["contas"].append(criar_conta_bancaria(num_conta_inicial))
                                 
    return usuarios[-1]


def listar_contas_usuario(usuario):

    print("\n\nContas Vinculadas ao usuario.\n")

    for conta in usuario['contas']:
        print(f" Número: {conta['agencia']}")
        print(f" Numero Conta: {conta['numero']}")
        print(f" Saldo: R$ {conta['saldo']:.2f}\n")
    
    return input("\nInforme o numero da conta na qual deseja realizar a transação ou digite 'novo' para cadastrar uma nova conta:  ")

def selecionar_conta_usuario(usuario, numero_conta):

     for conta in usuario["contas"]:
        if conta["numero"] == numero_conta:
            return conta
            

def criar_conta_bancaria(num_conta_inicial):
        agencia = '001'
        num_conta_inicial +=1

        return {"agencia": agencia, "numero":str(num_conta_inicial), "saldo":0.00}
        
           

login = '''
--#--Bem vindo ao Banco Python--#--

Informe seu CPF para acesso a sua conta

'''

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
num_conta_inicial = 5

usuarios = [
    {
        "nome": "João da Silva",
        "cpf": "11122233344",
        "data_nascimento":"28/01/1980",
        "contas": [
            {"agencia":"001","numero": "1",  "saldo": 1500.50},
            {"agencia":"001","numero": "2",  "saldo": 5000.00},
        ],
    },
    {
        "nome": "Maria de Souza",
        "cpf": "55566677788",
        "data_nascimento":"30/07/1980",
        "contas": [
            {"agencia":"001","numero": "3", "saldo": 250.75},
        ],
    },
    {
        "nome": "Antonio da Silva",
        "cpf": "99999999999",
        "data_nascimento":"15/12/1980",
        "contas": [
            {"agencia":"001","numero": "4", "saldo": 10000.00},
        ],
    },
] 
conta_usuario = {}

while True:
    cpf = input(login)
    usuario = criar_usuario(usuarios, cpf, num_conta_inicial)
    num_conta = listar_contas_usuario(usuario) 

    if (num_conta == 'novo'):
            usuario['contas'].append(criar_conta_bancaria(num_conta_inicial))
            num_conta = listar_contas_usuario(usuario) 
        
    conta_usuario = selecionar_conta_usuario(usuario,num_conta)
    
    while True:

        opcao = input(menu)

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            conta_usuario['saldo'],extrato = depositar(conta_usuario['saldo'], valor, extrato)
            '''
            if valor > 0:
                saldo += valor
                extrato += f"Depósito: R$ {valor:.2f}\n"

            else:
                print("Operação falhou! O valor informado é inválido.")
            '''
        elif opcao == "s":

            valor = float(input("Informe o valor do saque: "))
            conta_usuario['saldo'], extrato = sacar(conta_usuario['saldo'], valor, extrato, limite, numero_saques, LIMITE_SAQUES)
            '''
            excedeu_saldo = valor > saldo

            excedeu_limite = valor > limite

            excedeu_saques = numero_saques >= LIMITE_SAQUES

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
            '''
        elif opcao == "e":
            visualizar_extrato(conta_usuario['saldo'],extrato)
            '''
            print("\n================ EXTRATO ================")
            print("Não foram realizadas movimentações." if not extrato else extrato)
            print(f"\nSaldo: R$ {saldo:.2f}")
            print("==========================================")
            '''

        elif opcao == "n":
            num_conta = listar_contas_usuario(usuario)
        
        elif opcao == "u":
            cpf = input(login)
            usuario = criar_usuario(usuarios, cpf,num_conta_inicial)

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")