from Generica import Generica

class Cliente(Generica):

    #Construtor
    def __init__(self, nome, email, telefone, endereco):
        super().__init__(nome)
        self.email = email
        self.telefone = telefone
        self.endereco = endereco
    #metodo criado a partir do abstract da classe Generica
    def get_full_detalhes(self):
        return f"Nome: {self.nome}\nTelefone: {self.telefone}\nEndereço: {self.endereco}\nEmail: {self.email}"

    # metodo criado a partir do abstract da classe Generica
    def get_qtd(self):
        return 0
