# --- LOJA DE E-COMMERCE ---

estoque = {
    1: {"nome": "Teclado mecânico", "preco": 180.00, "quantidade": 15},
    2: {"nome": "Mouse Wireless", "preco": 190.00, "quantidade": 20},
    3: {"nome": "Monitor 24' Full HD", "preco": 850.00, "quantidade": 5},
    4: {"nome": "Fone de ouvido com fio", "preco": 70.00, "quantidade": 33},
    5: {"nome": "Fone de ouvido bluetooth", "preco": 120.00, "quantidade": 3},
    6: {"nome": "Gabinete", "preco": 1200.00, "quantidade": 23}
}

carrinho = {}

def visualizar_estoque():
    print("\n=== ESTOQUE DISPONÍVEL ===")
    print(f"{'ID':<5}{'Nome':<25}{'Preço (R$)':<15}{'Qtd Estoque':<15}")
    for id_produto, dados in estoque.items():
        print(f"{id_produto:<5}{dados['nome']:<25}{dados['preco']:<15.2f}{dados['quantidade']:<15}")
    print("============================\n")

def adicionar_item():
    visualizar_estoque()
    try:
        id_produto = int(input("Digite o ID do produto: "))
        if id_produto in estoque:
            quantidade = int(input("Digite a quantidade desejada: "))
            if quantidade <= estoque[id_produto]["quantidade"]:
                estoque[id_produto]["quantidade"] -= quantidade
                carrinho[id_produto] = {
                    "quantidade": quantidade,
                    "preco_unitario": estoque[id_produto]["preco"],
                    "total": quantidade * estoque[id_produto]["preco"],
                    "nome": estoque[id_produto]["nome"]
                }
                print("O produto foi adicionado ao carrinho!!")
            else:
                print(f"A quantidade que você digitou está acima do nosso estoque, a quantidade atual é {estoque[id_produto]['quantidade']}")
        else:
            print("Esse ID não existe no nosso estoque!")
    except ValueError:
        print("Entrada inválida. Digite apenas números.")

def visualizar_carrinho():
    if not carrinho:
        print("\nCarrinho vazio.\n")
        return
    print("\n=== CARRINHO DE COMPRAS ===")
    subtotal = 0
    print(f"{'Qtd':<5}{'Nome':<25}{'Preço Unitário':<20}{'Total Item':<15}")
    for dados in carrinho.values():
        total_item = dados["preco_unitario"] * dados["quantidade"]
        subtotal += total_item
        print(f"{dados['quantidade']:<5}{dados['nome']:<25}{dados['preco_unitario']:<20.2f}{total_item:<15.2f}")
    print(f"\nSubtotal: R$ {subtotal:.2f}\n")

def finalizar_compra():
    if not carrinho:
        print("Carrinho vazio. Adicione itens antes de finalizar a compra.")
        return
    subtotal = sum(item["total"] for item in carrinho.values())
    cupom = input("Você possui cupom de desconto? (Digite ou pressione Enter para continuar): ").strip()
    desconto = 0
    if cupom == "DEV10":
        desconto = subtotal * 0.10
    elif cupom == "DEV20":
        desconto = subtotal * 0.20
    elif cupom:
        print("Cupom inválido")

    print(f"\nValor total sem desconto: R$ {subtotal:.2f}")
    print(f"Valor do desconto: R$ {desconto:.2f}")
    print(f"Valor total a pagar: R$ {subtotal - desconto:.2f}")
    print("Compra realizada com sucesso!\n")

def menu():
    while True:
        print("=== MENU PRINCIPAL ===")
        print("[1] Visualizar Estoque")
        print("[2] Adicionar Item ao Carrinho")
        print("[3] Visualizar Carrinho")
        print("[4] Finalizar Compra")
        print("[0] Sair do Sistema")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            visualizar_estoque()
        elif opcao == "2":
            adicionar_item()
        elif opcao == "3":
            visualizar_carrinho()
        elif opcao == "4":
            finalizar_compra()
        elif opcao == "0":
            print("Encerrando sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.\n")

# Executar sistema
menu()