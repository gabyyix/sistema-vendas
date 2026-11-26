# ==========================
# Sistema de Vendas Terminal
# ==========================

# Banco de Dados Simulado (Estoque)
estoque = {
    1: {"nome": "Notebook", "preco": 3500.00, "quantidade": 5},
    2: {"nome": "Mouse", "preco": 150.00, "quantidade": 10},
    3: {"nome": "Teclado", "preco": 200.00, "quantidade": 8},
    4: {"nome": "Monitor", "preco": 1200.00, "quantidade": 4}
}

# Carrinho de Compras
carrinho = []

# Função: Visualizar Estoque
def visualizar_estoque():
    print("\n=== ESTOQUE DISPONÍVEL ===")
    print(f"{'ID':<5}{'Nome':<15}{'Preço (R$)':<15}{'Qtd Estoque':<15}")
    for id_produto, dados in estoque.items():
        print(f"{id_produto:<5}{dados['nome']:<15}{dados['preco']:<15.2f}{dados['quantidade']:<15}")
    print("============================\n")

# Função: Adicionar Item ao Carrinho
def adicionar_item():
    visualizar_estoque()
    try:
        id_produto = int(input("Digite o ID do produto: "))
        if id_produto not in estoque:
            print("❌ Produto inexistente.")
            return
        quantidade = int(input("Digite a quantidade desejada: "))
        if quantidade <= 0:
            print("❌ Quantidade inválida.")
            return
        if quantidade > estoque[id_produto]["quantidade"]:
            print("❌ Estoque insuficiente.")
            return

        # Reserva de estoque
        estoque[id_produto]["quantidade"] -= quantidade
        item = {
            "id": id_produto,
            "nome": estoque[id_produto]["nome"],
            "preco_unitario": estoque[id_produto]["preco"],
            "quantidade": quantidade
        }
        carrinho.append(item)
        print(f"✅ {quantidade}x {item['nome']} adicionado ao carrinho.\n")
    except ValueError:
        print("❌ Entrada inválida.\n")

# Função: Visualizar Carrinho
def visualizar_carrinho():
    if not carrinho:
        print("\n🛒 Carrinho vazio.\n")
        return
    print("\n=== CARRINHO DE COMPRAS ===")
    subtotal = 0
    print(f"{'Qtd':<5}{'Nome':<15}{'Preço Unitário':<20}{'Total Item':<15}")
    for item in carrinho:
        total_item = item["preco_unitario"] * item["quantidade"]
        subtotal += total_item
        print(f"{item['quantidade']:<5}{item['nome']:<15}{item['preco_unitario']:<20.2f}{total_item:<15.2f}")
    print(f"\nSubtotal: R$ {subtotal:.2f}\n")

# Função: Finalizar Compra
def finalizar_compra():
    if not carrinho:
        print("\n❌ Carrinho vazio. Adicione itens antes de finalizar.\n")
        return

    # Calcula subtotal
    subtotal = sum(item["preco_unitario"] * item["quantidade"] for item in carrinho)

    # Sistema de cupons
    cupom = input("Digite um cupom de desconto (ou Enter para continuar): ").strip().upper()
    desconto = 0
    if cupom == "DEV10":
        desconto = subtotal * 0.10
    elif cupom == "DEV20" and subtotal > 500:
        desconto = subtotal * 0.20
    elif cupom:
        print("⚠️ Cupom inválido. Prosseguindo sem desconto.")

    total = subtotal - desconto

    # Resumo do pedido
    print("\n=== RESUMO DO PEDIDO ===")
    print(f"Subtotal: R$ {subtotal:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Total a Pagar: R$ {total:.2f}")
    print("=========================\n")

    # Confirmação de pagamento
    confirmacao = input("Confirmar pagamento? (S/N): ").strip().upper()
    if confirmacao == "S":
        print("✅ Pagamento confirmado! Obrigado pela compra.\n")
        carrinho.clear()
    else:
        print("❌ Compra cancelada. Devolvendo itens ao estoque...\n")
        for item in carrinho:
            estoque[item["id"]]["quantidade"] += item["quantidade"]
        carrinho.clear()

# Loop principal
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
            print("👋 Encerrando sistema. Até logo!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.\n")

# Executar sistema
menu()
