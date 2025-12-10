# Implementação baseada no diagrama UML solicitado
from datetime import datetime

class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append({
            "tipo": type(transacao).__name__,
            "valor": transacao.valor,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        })

class Transacao:
    def registrar(self, conta):
        raise NotImplementedError

class Deposito(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        conta.depositar(self.valor)

class Saque(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        conta.sacar(self.valor)

class Conta:
    def __init__(self, cliente, numero):
        self.saldo = 0.0
        self.numero = numero
        self.agencia = "0001"
        self.cliente = cliente
        self.historico = Historico()

    def saldo_atual(self):
        return self.saldo

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            self.historico.adicionar_transacao(Saque(valor))
            return True
        return False

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.historico.adicionar_transacao(Deposito(valor))
            return True
        return False

class ContaCorrente(Conta):
    def __init__(self, cliente, numero, limite=500, limite_saques=3):
        super().__init__(cliente, numero)
        self.limite = limite
        self.limite_saques = limite_saques

class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)

class PessoaFisica(Cliente):
    def __init__(self, nome, cpf, data_nascimento, endereco):
        super().__init__(endereco)
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento

# Sistema simples de menu utilizando as classes
clientes = []
contas = []

def buscar_cliente(cpf):
    for cliente in clientes:
        if isinstance(cliente, PessoaFisica) and cliente.cpf == cpf:
            return cliente
    return None

def buscar_conta_por_cpf(cpf):
    cliente = buscar_cliente(cpf)
    if cliente and cliente.contas:
        return cliente.contas[0]
    return None

# Menus de interação

def menu_principal():
    print("\n===== MENU INICIAL =====")
    print("1. Criar cliente")
    print("2. Criar conta corrente")
    print("3. Entrar na conta")
    print("0. Sair")
    return int(input("Digite a opção: "))

def menu_conta():
    print("\n===== MENU CONTA =====")
    print("1. Depósito")
    print("2. Saque")
    print("3. Extrato")
    print("0. Sair")
    return int(input("Digite a opção: "))

def criar_cliente():
    nome = input("Nome: ")
    cpf = input("CPF: ")
    nascimento = input("Data de nascimento (dd/mm/aaaa): ")
    endereco = input("Endereço: ")

    if buscar_cliente(cpf):
        print("❌ CPF já cadastrado!")
        return

    cliente = PessoaFisica(nome, cpf, nascimento, endereco)
    clientes.append(cliente)
    print("✅ Cliente criado com sucesso!")

def criar_conta_corrente():
    cpf = input("CPF do cliente: ")
    cliente = buscar_cliente(cpf)

    if not cliente:
        print("❌ Cliente não encontrado!")
        return

    numero = len(contas) + 1
    conta = ContaCorrente(cliente, numero)
    cliente.adicionar_conta(conta)
    contas.append(conta)

    print(f"✅ Conta corrente criada! Número: {numero}")

def entrar_conta():
    cpf = input("Digite o CPF: ")
    conta = buscar_conta_por_cpf(cpf)

    if not conta:
        print("❌ Conta não encontrada!")
        return

    cliente = conta.cliente
    print(f"Bem-vindo(a), {cliente.nome}!")

    while True:
        opcao = menu_conta()
        if opcao == 1:
            valor = float(input("Valor do depósito: R$ "))
            if conta.depositar(valor):
                print("Depósito realizado!")
            else:
                print("Erro no depósito.")

        elif opcao == 2:
            valor = float(input("Valor do saque: R$ "))
            if conta.sacar(valor):
                print("Saque realizado!")
            else:
                print("Saldo insuficiente!")

        elif opcao == 3:
            print("===== EXTRATO =====")
            for t in conta.historico.transacoes:
                print(f"{t['data']} - {t['tipo']} - R$ {t['valor']:.2f}")
            print(f"Saldo atual: R$ {conta.saldo:.2f}")

        elif opcao == 0:
            break
        else:
            print("Opção inválida!")

# Execução do sistema
# tela_login()
