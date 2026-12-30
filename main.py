estoque = {}


def exibir_menu():
    print("\n" + "=" * 32)
    print("     SISTEMA DE ESTOQUE")
    print("=" * 32)
    print("1 - Cadastrar produto")
    print("2 - Consultar produtos")
    print("3 - Registrar venda")
    print("4 - Registrar entrada")
    print("5 - Ver estoque baixo")
    print("6 - Relatórios")
    print("0 - Sair")


def cadastrar_produto():
    nome = input("Nome do produto: ").strip().lower()
    if nome in estoque:
        print("Produto já cadastrado. Use a opção 4 para entrada.")
        return

    preco = float(input("Preço unitário: "))
    quantidade = int(input("Quantidade inicial: "))
    minimo = int(input("Estoque mínimo: "))

    estoque[nome] = {
        "preco": preco,
        "quantidade": quantidade,
        "minimo": minimo,
    }
    print(f"Produto '{nome}' cadastrado com sucesso!")


def consultar_produtos():
    if not estoque:
        print("Estoque vazio.")
        return

    print("\n--- PRODUTOS ---")
    for nome, dados in estoque.items():
        print(
            f"{nome.title()} | Preço: R$ {dados['preco']:.2f} | "
            f"Qtd: {dados['quantidade']} | Mín: {dados['minimo']}"
        )


def registrar_venda():
    nome = input("Produto vendido: ").strip().lower()
    if nome not in estoque:
        print("Produto não encontrado.")
        return

    qtd = int(input("Quantidade vendida: "))
    if qtd <= 0:
        print("Quantidade inválida.")
        return

    if qtd > estoque[nome]["quantidade"]:
        print("Estoque insuficiente para essa venda.")
        return

    estoque[nome]["quantidade"] -= qtd
    total = qtd * estoque[nome]["preco"]
    print(f"Venda registrada! Total: R$ {total:.2f}")


def registrar_entrada():
    nome = input("Produto de entrada: ").strip().lower()
    if nome not in estoque:
        print("Produto não encontrado.")
        return

    qtd = int(input("Quantidade recebida: "))
    if qtd <= 0:
        print("Quantidade inválida.")
        return

    estoque[nome]["quantidade"] += qtd
    print(f"Entrada registrada! Novo saldo: {estoque[nome]['quantidade']}")


def ver_estoque_baixo():
    baixos = [
        (nome, dados)
        for nome, dados in estoque.items()
        if dados["quantidade"] <= dados["minimo"]
    ]

    if not baixos:
        print("Nenhum produto com estoque baixo.")
        return

    print("\n--- ESTOQUE BAIXO ---")
    for nome, dados in baixos:
        print(f"{nome.title()}: {dados['quantidade']} (mínimo: {dados['minimo']})")


def relatorios():
    total_itens = sum(d["quantidade"] for d in estoque.values())
    valor_total = sum(d["preco"] * d["quantidade"] for d in estoque.values())

    print("\n--- RELATÓRIOS ---")
    print(f"Tipos de produtos cadastrados: {len(estoque)}")
    print(f"Total de unidades em estoque: {total_itens}")
    print(f"Valor patrimonial estimado: R$ {valor_total:.2f}")


def main():
    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            consultar_produtos()
        elif opcao == "3":
            registrar_venda()
        elif opcao == "4":
            registrar_entrada()
        elif opcao == "5":
            ver_estoque_baixo()
        elif opcao == "6":
            relatorios()
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()