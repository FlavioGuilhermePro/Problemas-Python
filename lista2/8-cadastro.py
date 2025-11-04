produtos = []

def buscar_produto_por_codigo_simples(codigo):
    """Funcao auxiliar para encontrar um produto pelo codigo."""
    for produto in produtos:
        if produto['codigo'] == codigo:
            return produto
    return None

def cadastrar_produto_simples():
    print("\n--- 1. Cadastrar Produto ---")
    while True:
        try:
            codigo = int(input("Digite o codigo do produto: "))
            if buscar_produto_por_codigo_simples(codigo):
                print("ERRO: Ja existe um produto com este codigo.")
                continue
            break
        except ValueError:
            print("Codigo invalido. Digite um numero inteiro.")

    nome = input("Digite o nome do produto: ")
    while True:
        try:
            preco = float(input("Digite o preco (R$): "))
            quantidade = int(input("Digite a quantidade em estoque: "))
            if preco < 0 or quantidade < 0:
                 print("Preco e quantidade nao podem ser negativos.")
                 continue
            break
        except ValueError:
            print("Entrada invalida. Digite numeros para preco e quantidade.")

    novo_produto = {
        'codigo': codigo, 
        'nome': nome, 
        'preco': preco, 
        'quantidade': quantidade
    }
    produtos.append(novo_produto)
    print(f"\nProduto '{nome}' cadastrado com sucesso!")

def editar_produto_simples():
    print("\n--- 2. Editar Produto ---")
    try:
        codigo = int(input("Digite o codigo do produto a ser editado: "))
    except ValueError:
        print("Codigo invalido.")
        return

    produto = buscar_produto_por_codigo_simples(codigo)

    if produto:
        print(f"Produto encontrado: {produto['nome']}")
        novo_nome = input(f"Novo nome (atual: {produto['nome']}): ")
        if novo_nome:
            produto['nome'] = novo_nome
        
        while True:
            try:
                novo_preco = input(f"Novo preco (atual: R$ {produto['preco']:.2f}): ")
                if novo_preco:
                    produto['preco'] = float(novo_preco)
                
                nova_quantidade = input(f"Nova quantidade (atual: {produto['quantidade']}): ")
                if nova_quantidade:
                    produto['quantidade'] = int(nova_quantidade)
                break
            except ValueError:
                print("Entrada invalida para preco ou quantidade.")

        print("Produto alterado com sucesso!")
    else:
        print("Produto nao encontrado.")

def excluir_produto_simples():
    print("\n--- 3. Excluir Produto ---")
    try:
        codigo = int(input("Digite o codigo do produto a ser excluido: "))
    except ValueError:
        print("Codigo invalido.")
        return

    produto = buscar_produto_por_codigo_simples(codigo)
    
    if produto:
        produtos.remove(produto)
        print(f"Produto '{produto['nome']}' excluido com sucesso!")
    else:
        print("Produto nao encontrado.")

def buscar_produto_simples():
    print("\n--- 4. Buscar Produto por Codigo ---")
    try:
        codigo = int(input("Digite o codigo do produto para buscar: "))
    except ValueError:
        print("Codigo invalido.")
        return
        
    produto = buscar_produto_por_codigo_simples(codigo)

    if produto:
        print("\n--- Detalhes do Produto ---")
        print(f"Codigo: {produto['codigo']}")
        print(f"Nome: {produto['nome']}")
        print(f"Preco: R$ {produto['preco']:.2f}")
        print(f"Quantidade: {produto['quantidade']}")
        print("---------------------------")
    else:
        print("Produto nao encontrado.")

def gerar_relatorio_simples():
    print("\n--- 5. Relatorio de Produtos ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
        
    for p in produtos:
        print(f"COD: {p['codigo']:<4} | NOME: {p['nome']:<15} | PRECO: R$ {p['preco']:.2f} | QTD: {p['quantidade']}")
    print(f"\nTotal de {len(produtos)} produtos cadastrados.")

def menu_principal_simples():
    while True:
        print("\n==============================")
        print("       MENU DE PRODUTOS       ")
        print("==============================")
        print("1. Cadastrar Produto")
        print("2. Editar Produto")
        print("3. Excluir Produto")
        print("4. Buscar produto por codigo")
        print("5. Gerar relatorio de produtos")
        print("6. Sair")
        
        opcao = input("Escolha uma opcao: ")
        
        if opcao == '1':
            cadastrar_produto_simples()
        elif opcao == '2':
            editar_produto_simples()
        elif opcao == '3':
            excluir_produto_simples()
        elif opcao == '4':
            buscar_produto_simples()
        elif opcao == '5':
            gerar_relatorio_simples()
        elif opcao == '6':
            print("Saindo do sistema. Ate mais!")
            break
        else:
            print("Opcao invalida. Tente novamente.")