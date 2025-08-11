# Importando as bibliotecas

from datetime import datetime
from rich.console import Console
from rich.table import Table

console = Console()

# banco de dados simples
clientes = {}

# Cardapio da cafeteria
cardapio = {
    1: {"item": "Café Expresso", "preco": 5.00},
    2: {"item": "Capuccino", "preco": 7.00},
    3: {"item": "Latte", "preco": 6.50},
    4: {"item": "Pão de Queijo", "preco": 4.00},
    5: {"item": "Croissant", "preco": 6.00},
    6: {"item": "Bolo de Chocolate", "preco": 5.50},
    7: {"item": "Pão de Sal", "preco": 2.50},
    8: {"item": "Suco de Uva", "preco": 4.50},
    9: {"item": "Suco de Maracujá", "preco": 4.50},
    10: {"item": "Suco de Laranja", "preco": 4.50},
    11: {"item": "Misto Quente", "preco": 6.50},
    12: {"item": "Pizza (fatia)", "preco": 7.00},
    13: {"item": "Cachorro Quente", "preco": 8.00},
    14: {"item": "Coxinha", "preco": 5.00}
}

# Função para mostrar o cardapio personalizado com cores usando o rich
def mostrar_cardapio():
    table = Table(title="Cardápio Tia Rosa") 
    table.add_column("Código", style="cyan", justify="right")
    table.add_column("Item", style="magenta")
    table.add_column("Preço", style="green", justify="right")

    for codigo, dados in cardapio.items():
        table.add_row(str(codigo), dados["item"], f"R${dados['preco']:.2f}")

    console.print(table)

# Cadastro do cliente
def cadastrar_cliente():
    cpf = input("Digite o CPF do cliente: ")
    if cpf in clientes:
        print("Cliente já cadastrado.")
    else:
        nome = input("Digite o nome do cliente: ")
        clientes[cpf] = {"nome": nome, "compras": []}
        print(f"Cliente {nome} cadastrado com sucesso!")

# Login do cliente
def login_cliente():
    cpf = input("Digite o CPF do cliente: ")
    if cpf in clientes:
        cliente = clientes[cpf]
        print(f"\nBem-vindo de volta, {cliente['nome']}!")
        mostrar_historico(cliente)
        return cpf
    else:
        print("Cliente não encontrado. Deseja cadastrar? (s/n)")
        op = input(">>> ").lower()
        if op == 's':
            cadastrar_cliente()
        return None

# Historico de compras
def mostrar_historico(cliente):
    print("\n--- Histórico de Compras ---")
    if cliente["compras"]:
        for compra in cliente["compras"]:
            data = compra["data"]
            itens = ', '.join(compra["itens"])
            total = compra.get("total", 0.0)
            print(f"{data}: {itens} | Total: R${total:.2f}")
    else:
        print("Nenhuma compra registrada ainda.")

# Função para registrar nova compra
def fazer_pedido(cpf):
    if cpf is None or cpf not in clientes:
        print("Nenhum cliente logado.")
        return

    mostrar_cardapio()

    itens_escolhidos = []
    total = 0.0

    while True:
        escolha = input("Digite o número do item (ou '0' pra finalizar): ")
        if escolha == '0':
            break
        elif escolha.isdigit() and int(escolha) in cardapio:
            codigo = int(escolha)
            item = cardapio[codigo]["item"]
            preco = cardapio[codigo]["preco"]
            itens_escolhidos.append(item)
            total += preco
            print(f"'{item}' adicionado ao pedido. Preço: R${preco:.2f}")
        else:
            print("Código inválido, tente novamente.")

    if itens_escolhidos:
        data = datetime.now().strftime("%d/%m/%Y %H:%M")
        compra = {
            "data": data,
            "itens": itens_escolhidos,
            "total": round(total, 2)
        }
        clientes[cpf]["compras"].append(compra)

        print("Pedido registrado com sucesso!")
        print(f"Total do pedido: R${total:.2f}")

        # Comprovante personalizado com rich
        console.print("\n[bold green]--- Comprovante ---[/bold green]")
        print(f"Cliente: {clientes[cpf]['nome'].upper()}")
        print(f"Data: {data}")
        print(f"Itens: {', '.join(itens_escolhidos)}")
        print(f"Total: R${total:.2f}")
        print("---------------------")
    else:
        print("Nenhum item selecionado.")

# Menu principal
def menu():
    cpf_logado = None
    while True:
        print("\n==== Coffee Shops Tia Rosa ====")
        print("1. Login do Cliente")
        print("2. Cadastrar Cliente")
        print("3. Fazer Pedido")
        print("4. Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            cpf_logado = login_cliente()
        elif escolha == '2':
            cadastrar_cliente()
        elif escolha == '3':
            fazer_pedido(cpf_logado)
        elif escolha == '4':
            print("Encerrando o sistema. Volte sempre!")
            break
        else:
            print("Opção inválida.")

menu()
