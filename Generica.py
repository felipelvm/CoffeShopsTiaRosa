#Classe ABC é base usada para criar classes abstratas
#O abstractmethod é um decorador usado para definir um metodo abstrato
from abc import ABC, abstractmethod

#Classe genérica para reuso de código das outras classes, uma vez que as funções de cadastro e busca de produtos e clientes são as mesmas
class Generica(ABC):
    def __init__(self, nome):
        self.nome = nome

    def get_nome(self):
        return self.nome

    @abstractmethod
    def get_full_detalhes(self):
        pass

    @abstractmethod
    def get_qtd(self):
        pass
