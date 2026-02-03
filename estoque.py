produtos = []
proximo_id = 1


def cadastrar_produto():
    global proximo_id
    nome = input('Qual o nome do produto: ')
    while True:
        try:
            quant = int(input('Quantidade do produto: '))
            if quant < 0:
                print('Digite um Numero Positivo')
                continue
            break
        except ValueError:
            print('Digite um Numero Valido')
    produto = {
        'nome': nome,
        'quantidade': quant,
        'id': proximo_id
    }
    produtos.append(produto)
    proximo_id += 1
    return 'Produto cadastrado com sucesso'


def listar_produtos():
    if not produtos:
        return 'Nenhum produto encontrado'

    for produto in produtos:
        print(f"ID: {produto['id']} | Nome: {produto['nome']} | Quantidade: {produto['quantidade']}")


def atualizar_produto():
    if not produtos:
        return 'Nenhum produto encontrado'
    produto_encontrado = None
    while True:
        try:
            id_produto = int(input('Qual o ID do produto que deseja atualizar: '))
            for produto in produtos:
                if produto['id'] == id_produto:
                    produto_encontrado = produto
                    break
            if produto_encontrado is None:
                print('Id Invalido')
                continue
        except ValueError:
            print('ID Invalido')
            continue
        if produto_encontrado is not None:
            print('O que deseja atualizar?')
            print('1 - Quantidade do produto')

            try:
                resp = int(input('Escolha uma opção: '))
            except ValueError:
                return 'Opção inválida'

            if resp == 1:
                try:
                    nova_quantidade = int(input('Digite a nova quantidade: '))
                    if nova_quantidade < 0:
                        return 'Quantidade não pode ser negativa'
                except ValueError:
                    return 'Quantidade inválida'

                produto_encontrado['quantidade'] = nova_quantidade
                return 'Produto atualizado com sucesso'

            else:
                return 'Opção inválida'




def remover_produto():
    if not produtos:
        return 'Nenhum Produto Registrado'
    try:
        id_produto = int(input('qual o id do produto que deseja remover'))
    except ValueError:
        return 'Id Invalido'
    for produto in produtos:
        if produto['id'] == id_produto:
            produtos.remove(produto)
            return 'Produto Removido com Sucesso'
    return 'Produto nao Encontrado'




