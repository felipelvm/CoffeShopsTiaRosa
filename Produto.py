from Generica import Generica

class Produto(Generica):

    #Construtor
    def __init__(self, nome, preco, qtd):
        super().__init__(nome)
        self.preco = preco
        self.qtd = qtd

    # metodo criado a partir do abstract da classe Generica
    def get_full_detalhes(self):
        return f"Nome: {self.nome}\nPreço: {self.preco}\nQuantidade: {self.qtd}"

    # metodo criado a partir do abstract da classe Generica
    def get_qtd(self):
        return self.qtd
