from src.model.DAO.base_db import BaseBD

class Fornecedor_DAO:

    def __init__(self):
        self.__conn = BaseBD("fornecedor.json")

    def addFornecedor(self, data: dict):
        try:
            self.__conn.salve(data)
            return "Fornecedor salvo com sucesso !"
        except Exception as e:
            raise ValueError("Erro no momento de salvar fornecedor no banco de dados", e)

    def lerFornecedor(self):
        return self.__conn.readList()

    def deletarFornecedor(self, id_fornecedor):
        nova_lista = [fornecedor for fornecedor in self.lerFornecedor() if fornecedor ["id"] != id_fornecedor]
        if len (nova_lista) == len(self.lerFornecedor()):
            raise ValueError ("Nenhum fornecedor encontrado !")

        self.__conn.salveList(nova_lista)
        print("Deletado com sucesso !")

    def buscarPorID(self, id):
        try:
            fornecedorEncontrado = [fornecedor for fornecedor in self.lerFornecedor() if fornecedor["id"] == id][0]
            return fornecedorEncontrado
        except:
            raise ValueError("Fornecedor não existe no sistema")
