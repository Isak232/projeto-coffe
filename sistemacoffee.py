
cardapio = [{"nome": "cafe expresso", "preco": 4.99, "descricao": "cafe feito com graos selecionados."},
            {"nome": "suco de laranja", "preco": 6.99,
                "descricao": "suco de laranja natural."},
            {"nome": "bolo de cenoura", "preco": 7.90, "descricao": "fatia de bolo com cobertura de chocolate."}]

# Lista que vai guardar os dados de cada cliente cadastrado.
clientes_cadastrados = []
# Lista para armazenar o histórico de todos os pedidos finalizados.
pedidos = []
# Contador para garantir que cada comanda tenha um ID, Começa em 1.
id_proxima_comanda = 1

# Funções auxiliares repetitivas


def limpar_tela():
    # Função simples para limpar o sistema
    print("\033[H\033[J", end="")

# Funções principais do sistema


def exibir_cardapio():
    """Mostra o cardápio completo de forma organizada."""
    limpar_tela()
    print("Cardapio do Tia Rosa Coffee\n")
    # verifica se a lista de cardápio não está vazia.
    if not cardapio:
        print("O cardapio esta vazio no momento.")
    else:
        for i, produto in enumerate(cardapio):
            # Usando o método .format() aqui para variar
            print("[{}] - {} (R$ {:.2f}): {}".format(i + 1,
                  produto['nome'], produto['preco'], produto['descricao']))

     # linha separadora para melhor visualização.
    print("\n-----------------------------------------")


def adicionar_produto_cardapio():
    # Função para adicionar novos produtos
    limpar_tela()
    print("Adicionar Novo Produto ao Cardapio\n")
    # pede ao usuário as informações do novo produto.
    nome = input("Digite o nome do novo produto: ")

    # loop de validação para a entrada do preço, Ele só sai do loop quando um número válido é digitado.
    while True:
        try:
            preco_str = input("Digite o preco do produto (ex: 2.99): ")
            preco = float(preco_str)
            # se a conversão para float funcionar, o 'break' encerra o loop.
            break
        # se a conversão falhar (ex: usuário digita texto), o 'except' é ativado.
        except ValueError:
            print("\nErro: digite um valor numerico para o preco.")

    descricao = input("Digite a descricao do produto: ")

    novo_prod = {"nome": nome, "preco": preco, "descricao": descricao}
    cardapio.append(novo_prod)

    print(f"\nProduto '{nome}' foi adicionado ao cardapio com sucesso!")
    print("-------------------------------------------------")
    input("Pressione enter para voltar ao menu.")

# Serve para cadastrar um novo cliente.


def cadastrar_cliente():
    limpar_tela()
    print("Cadastro de cliente\n")
    nome = input("Digite o nome do cliente: ")
    telefone = input("Digite o telefone do cliente: ")

    # cria um dicionário com os dados do cliente e adiciona a lista.
    novo_cliente = {"nome": nome, "telefone": telefone}
    clientes_cadastrados.append(novo_cliente)

    print(f"\nCliente '{nome}' cadastrado com sucesso!")
    print("--------------------------------")
    input("Pressione enter para voltar ao menu.")

# Abre uma nova comanda e adiciona os itens.


def abrir_comanda():
    # A palavra-chave "global" é essencial aqui,ela evita o erro "UnboundLocalError"
    global id_proxima_comanda
    limpar_tela()
    print("Abrir comanda\n")

    if not clientes_cadastrados:
        print("Cadastre um cliente primeiro.")
        input("\nPressione enter para voltar ao menu.")
        return  # 'return' encerra a função rapidamente.

    print("Selecione o cliente:")
    for i, cliente in enumerate(clientes_cadastrados):
        print(f"[{i + 1}] - {cliente['nome']}")
    # bloco try-except para garantir que o usuário digite um número de cliente válido.
    try:
        escolha_cliente = int(input("\nDigite o numero do cliente: ")) - 1
        cliente_selecionado = clientes_cadastrados[escolha_cliente]
    except (ValueError, IndexError):
        print("\nOpcao invalida!")
        input("Pressione enter para voltar ao menu.")
        return

    # variáveis temporárias para guardar os dados apenas do pedido atual.
    pedido_atual = []
    total_pedido = 0.0

# loop principal para adicionar outroa itens a comanda, continua até o usuário digitar '0'.
    while True:
        limpar_tela()
        print(f"Cliente: {cliente_selecionado['nome']}")
        print(f"Total parcial: R$ {total_pedido:.2f}\n")

        exibir_cardapio()

        escolha_produto = input(
            "Digite o numero do produto (ou '0' para finalizar): ")

        if escolha_produto == '0':
            break

        try:
            indice_produto = int(escolha_produto) - 1
            produto_escolhido = cardapio[indice_produto]

            pedido_atual.append(produto_escolhido)
            total_pedido += produto_escolhido['preco']
            # print(f"Debug: item adicionado -> {produto_escolhido['nome']}") # típico comentário de depuração
            print(f"\n>> Item '{produto_escolhido['nome']}' adicionado.")
            input("Pressione enter para continuar...")

        except (ValueError, IndexError):
            print("\nOpcao de produto invalida! Tente novamente.")
            input("Pressione enter para continuar.")

    if not pedido_atual:
        print("\nComanda vazia, pedido cancelado.")
    else:
        nova_comanda = {
            "comanda_id": id_proxima_comanda,
            "cliente": cliente_selecionado,
            "itens": pedido_atual,
            "total": total_pedido
        }
        pedidos.append(nova_comanda)
        # incrementa o id para que a próxima comanda seja única.
        id_proxima_comanda += 1
        print("\nComanda Finalizada")
        print(f"Comanda No: {nova_comanda['comanda_id']}")
        print(f"Cliente: {nova_comanda['cliente']['nome']}")
        print(f"Valor Total: R$ {nova_comanda['total']:.2f}")
        input("\nPressione enter para voltar ao menu.")


def listar_pedidos():
    # Função para ver o histórico de vendas.
    limpar_tela()
    print("Historico de Comandas\n")
    if not pedidos:
        print("Nenhuma comanda foi feita ainda.")
    else:
        # intera a lista de pedidos e imprime os detalhes de cada um.
        for comanda in pedidos:
            print(
                f"ID da Comanda: {comanda['comanda_id']} | Cliente: {comanda['cliente']['nome']}")
            print("Itens:")
            # um segundo loop para listar os itens dentro de cada comanda.
            for item in comanda['itens']:
                print(f"    - {item['nome']}")
            print(f"  Total: R$ {comanda['total']:.2f}")
            print("-" * 25)

    input("\nPressione enter para voltar ao menu.")


# Loop principal do programa, é praticamente o que liga esse "motor"
def main():
    # loop infinito que mantém o menu principal rodando até o usuário escolher sair.
    while True:
        limpar_tela()
        print("Sistema do Coffee Shops Tia Rosa")
        print("\nMenu Principal:")
        print("1 - Ver Cardapio")
        print("2 - Adicionar Produto ao Cardapio")
        print("3 - Cadastrar Cliente")
        print("4 - Abrir Nova Comanda")
        print("5 - Ver Historico de Vendas")
        print("6 - Sair")

        opcao = input("\n>> Digite sua escolha: ")
        # estrutura de decisão que chama a função baseada na escolha do usuário.
        if opcao == '1':
            exibir_cardapio()
            input("Pressione enter para voltar.")
        elif opcao == '2':
            adicionar_produto_cardapio()
        elif opcao == '3':
            cadastrar_cliente()
        elif opcao == '4':
            abrir_comanda()
        elif opcao == '5':
            listar_pedidos()
        elif opcao == '6':
            print("\nSaindo do sistema!")
            break
        else:
            print("\nOpcao invalida!")
            input("Pressione enter para tentar novamente.")


# Executa o programa
if __name__ == "__main__":
    main()