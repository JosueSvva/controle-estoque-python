import estoque



while True:
    print('\n1 - Cadastrar produto')
    print('2 - Listar produtos')
    print('3 - Atualizar Produto')
    print('4 - Remover Produto ')
    print('5 - Sair ')
    while True:
        try:
            resp = int(input('Digite a opçao desejada'))
            break
        except ValueError:
            print('Por favor Digite um Numero Valido')



    if resp == 1:
        print(estoque.cadastrar_produto())

    elif resp == 2:
        print(estoque.listar_produtos())

    elif resp == 3:
        print(estoque.atualizar_produto())

    elif resp == 4:
        print(estoque.remover_produto())

    elif resp == 5:
        print('Saindo....')
        break




    else:
        print('Opção inválida')