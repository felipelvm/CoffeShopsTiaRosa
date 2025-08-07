class SistemaCadastro:
    #construtor da lista
    def __init__(self):
        self.lista = []

    #metodo para adicionar intens à lista
    def adicionar(self, item):
        self.lista.append(item)
        print("Cadastrado com sucesso.")

    #metodo para buscar dentro da lista, no atributo nome, algum nome conforme digitado pelo usuario na classe principal
    def buscar_por_nome(self, nome_busca):
        for item in self.lista:

            #tratamento para colocar tudo como minúscula
            if item.get_nome().lower() == nome_busca.lower():
                return item
        return None

    #metodo para buscar dentro da lista um nome específico e uma quantidade específica desse item com este nome
    def buscar_cardapio(self, nome_busca, quantidade):
        for item in self.lista:
            if item.get_nome().lower() == nome_busca.lower() and item.get_qtd() >= quantidade:
                print("Receita disponível")
                print("Ingredientes:\n")
                print(item.get_nome())
                print(item.get_qtd())
                return
        print("Receita indisponível")

    def listar_todos(self):
        if not self.lista:
            print("Nenhum item cadastrado.")
        else:

            #Uso do for para percorrer todos os itens que estão dentro da lista previamente criada e mostrar tudo que está criado dentro dela
            for i, item in enumerate(self.lista, 1):
                print(f"{i}° - {item.get_full_detalhes()}")
