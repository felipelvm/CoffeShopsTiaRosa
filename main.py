#Importação das outras classes na classe principal
from Cliente import Cliente
from Produto import Produto
from SistemaCadastro import SistemaCadastro

def main():
    #Criação dos objetos da Classe SistemaCadastro. Um para o cadastro de produtos e outro para o cadastro de clientes
    cadastro_clientes = SistemaCadastro()
    cadastro_produtos = SistemaCadastro()

    #Criação do menu principal do programa, com as opções de escolha para abertura dos submenus
    #Uso do while True para o menu ficar sempre ativo
    while True:
        print("\n+-+-SEJA BEM VINDO AO SISTEMA DO Coffee Shops Tia Rosa!-+-+\n")
        print("Insira qual subsistema deseja acessar:")
        print("1 - Cadastro de Clientes")
        print("2 - Controle de estoque de produtos")
        print("3 - Detalhamento cardápio")
        print("4 - Sair")

        #Uso de if else para escolha das opções
        opcao = input("Digite a opção: ")

        if opcao == '1':
            while True:
                print("\n----Cadastro de Clientes----")
                print("1 - Adicionar Cliente")
                print("2 - Buscar Cliente")
                print("3 - Ver lista de Clientes")
                print("4 - Sair para Menu principal")
                sub_opcao = input("Escolha uma opção: ")

                # Uso de match case para escolha das opções
                match sub_opcao:
                    case "1":
                        nome = input("Digite o nome do Cliente: ")
                        telefone = input("Digite o telefone do Cliente (11 dígitos): ")

                        #Tratamento de erro para garantir que o usuário insira um número e tenha 11 digitos
                        while not (telefone.isdigit() and len(telefone) == 11):
                            telefone = input("Telefone inválido. Digite exatamente 11 números: ")

                        #Tratamento de erro para garantir que o usuário insira o caractere @ de e-mail
                        email = input("Digite o email do Cliente: ")
                        while '@' not in email:
                            email = input("E-mail inválido. Digite novamente: ")

                        #Tratamento de erro para garantir que o usuário insira vírgula na separação do endereço
                        endereco = input("Digite o endereço (separado por vírgulas): ")
                        while ',' not in endereco:
                            endereco = input("Insira novamente, separando as informações por vírgulas: ")

                        #Criação do objeto cliente da classe Cliente com os inputs previamente inseridos pelo usuário
                        cliente = Cliente(nome, email, telefone, endereco)

                        #uso do metodo .adicionar do objeto cadastro_clientes da classe SistemaCadastro, para adicionar esse objeto cliente à list que está na classe SistemaCadastro
                        cadastro_clientes.adicionar(cliente)

                    case "2":
                        nome = input("Digite o nome do cliente para buscar: ")

                        #Uso do metodo buscar_por_nome para procurar se existe algum cliente cadastrado com esse nome, da classe Cliente, utilizando o objeto previamente criado 'cliente'.
                        cliente = cadastro_clientes.buscar_por_nome(nome)
                        if cliente:
                            print("Cliente encontrado:\n" + cliente.get_full_detalhes())
                        else:
                            print("Cliente não encontrado.")

                    case "3":

                        #Uso do metodo listar_todos pelo objeto cadastro_clientes da classe SistemaCadastro, a fim de listar tudo que está cadastrado
                        cadastro_clientes.listar_todos()

                    case "4":
                        break

        elif opcao == '2':
            while True:
                print("\n----Cadastro de Produtos----")
                print("1 - Adicionar Produto")
                print("2 - Buscar Produto")
                print("3 - Ver estoque")
                print("4 - Sair para Menu Principal")
                sub_opcao = input("Escolha uma opção: ")

                # Uso de match case para escolha das opções
                match sub_opcao:
                    case "1":
                        nome = input("Digite o nome do Produto: ")
                        preco = input("Digite o preço do Produto: ")
                        qtd = int(input("Digite a quantidade do Produto: "))

                        # Criação do objeto produto da classe Produto com os inputs previamente inseridos pelo usuário
                        produto = Produto(nome, preco, qtd)

                        # uso do metodo .adicionar do objeto cadastro_produtos da classe SistemaCadastro, para adicionar esse objeto produto à list que está na classe SistemaCadastro
                        cadastro_produtos.adicionar(produto)

                    case "2":
                        nome = input("Digite o nome do produto para buscar: ")

                        # Uso do metodo buscar_por_nome para procurar se existe algum produto cadastrado com esse nome, da classe Produto, utilizando o objeto previamente criado 'produto'.
                        produto = cadastro_produtos.buscar_por_nome(nome)
                        if produto:
                            print("Produto encontrado:\n" + produto.get_full_detalhes())
                        else:
                            print("Produto não encontrado.")

                    case "3":

                        # Uso do metodo listar_todos pelo objeto cadastro_produtos da classe SistemaCadastro, a fim de listar tudo que está cadastrado
                        cadastro_produtos.listar_todos()

                    case "4":
                        break

        elif opcao == '3':
            print("\n----Cardápio Coffe Shops----")
            print("1 - Café Expresso R$ 2,99")
            print("2 - Leite R$ 3,99")
            print("3 - Chá R$ 1,99")
            print("4 - Sair para Menu Principal")
            cardapio_opcao = input("Escolha uma opção: ")

            #atraves do metodo buscar_cardapio dentro da classe SistemaCadastro acessada pelo objeto cadastro_produto, busca-se se existe algum produto cadastrado e a quantidade mínima, para retornar se a receita está disponível
            if cardapio_opcao == '1':
                cadastro_produtos.buscar_cardapio("Café", 1)
            elif cardapio_opcao == '2':
                cadastro_produtos.buscar_cardapio("Leite", 1)
            elif cardapio_opcao == '3':
                cadastro_produtos.buscar_cardapio("Chá", 1)
            elif cardapio_opcao == '4':
                break
        elif opcao == '4':
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
