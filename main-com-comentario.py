#programa com comentarios para estudo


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

#função que cadastrar produto e verifica se já existe o produto cadastrado no sistema

def cadastrar_produto():
    nome = input("Nome do produto").strip().lower() #--> - .strip(): remove espaços no início e no final. - .lower(): transforma as letras em minúsculas.
    if nome in estoque:
        print("Produto já cadastrado.")
        return

    preco = float(input("Preço unitario: "))
    quantidade = int(input("Quantidade inicial:"))
    minimo = int(input("Estoque minímo: "))

#armazenamendo os dados dos produtos no local
    estoque [nome] = {
    "preco":preco,
    "quantidade":quantidade,
    "minimo":minimo,
     }
    print(f"Produto '{nome}' cadastrado com sucesso!")

#consulta de vericação de dados 
def consultar_produtos():
    if not estoque:
        print("Estoque vazio.")
        return

    print("\n--- PRODUTOS ---")

    for nome, dados in estoque.items():
        print(
            # nome.title()-->Transforma a primeira letra de cada palavra em maiúscula.
            # dados['preco'] --> É especialmente útil para apresentar preços. igual em dados['quantidade'] e dados['minimo'] abaixo
            f"{nome.title()} | Preço: R$ {dados['preco']:.2f} | "  
            f"Qtd: {dados['quantidade']} | Mín: {dados['minimo']}"
        )

#registrar uma venda e atualizar automaticamente a quantidade disponível no estoque
def registrar_venda():
    nome = input("Produto vendido: ").strip().lower() #--> - .strip(): remove espaços no início e no final. - .lower(): transforma as letras em minúsculas.

    if nome not in estoque:  # o not inverte a condicção "in": verifica se existe e o "not in" verifica se nao existe
        print("Produto não encontrado.")
        return

    qtd = int(input("Quantidade vendida: "))
    if qtd <=0:
        print("Quantidade inválida.")
        return

#acesso ao dicionario 
        #--> estoque[nome]: encontra o produto pelo nome , 
        #["quantidade"]: acessa a quantidade daquel produto ex: 10>8 e verdadeira pos tem 10 est eo cliente quer 8 unid
    if qtd > estoque[nome]["quantidade"]:
        print("Estoque insuficiente para essa venda.")
        return

#atualizando a quantidade de estoque

# O operador -= significa subtrair um valor da variável e guardar o resultado nela mesma.
    estoque[nome]["quantidade"] -= qtd
    total = qtd * estoque[nome]["preco"]
    print(f"Venda registrada! Total: R$ {total:.2f}")

# registrar a entrada de produtos e aumentar automaticamente a quantidade disponível no estoque.

def registrar_entrada():
    nome = input("Produto de entrada: ").strip().lower()
    if nome not in estoque: # not in = não existe dentro de "Se o nome do produto NÃO estiver dentro do estoque, execute o código abaixo."
        print("Produto não encontrado.")
        return

    qtd = int(input("Quantidade recebida: "))
    if qtd <= 0:
        print("Quantidade inválida.")
        return

    estoque[nome]["quantidade"] += qtd
    print(f"Entrada registrada! Novo saldo: {estoque[nome]['quantidade']}")

#Identificar todos os produtos cuja quantidade disponível seja menor ou igual ao estoque mínimo definido no cadastro.
def ver_estoque_baixo():

    #criando uma nova lista com nome baixos, essa lista receberá somente os produtos que atendem à condição de estoque baixo.
    baixos = [
        (nome, dados) #--> quando encontrar um produto com estoque baixo, você precisará saber tanto o nome dele quanto suas informações.
        for nome, dados in estoque.items() #--> Essa parte percorre todos os produtos cadastrados.
        if dados["quantidade"] <= dados["minino"]
        # dados["quantidade"] Acessa a quantidade atual do produto.
        #dados["minimo"] Acessa o estoque mínimo definido no cadastro.
        #A quantidade atual desse produto é menor ou igual à quantidade mínima permitida?
    ]

    if not baixos:
        print("Nenhum produto com estoque baixo.")
        return


# programa vai percorrer a lista gerada baixos e mostrar as quantidade minima do estoque
    print("\n--- ESTOQUE BAIXO ---")
    for nome, dados in baixos:
        print(f"{nome.title()}: {dados['quantidade']} (mínimo: {dados['minimo']})")



def relatorios():
    #para cada conjunto de dados dos produtos dentro do estoque, faça uma coisa
    #estoque.values() → acessa os dados de todos os produtos.
    #for → percorre esses dados.
    #d → é uma variável que recebe os dados de um produto por vez.
    total_itens = sum(d["quantidade"] for d in estoque.values())
    valor_total = sum(d["preco"]*d["quantidade"] for d in estoque.values())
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