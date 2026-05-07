from src.model.DAO.base_db import BaseBD

class Estoque(BaseBD):

    def __init__(self):
        super().__init__("estoque.json")

    def ler_estoque(self):
        return self.readList()

    def add_novo_produto_estoque(self, data):
        data["quantidade"] = 0
        self.salve(data)
        print("Add com sucesso o produto no estoque")

    def somar_produto_estoque(self, id_produto, quantidade):
        linha, produto = [(index, produto) for index, produto in enumerate(self.ler_estoque()) if produto ["id"] == id_produto][0]
        produto["quantidade"] += quantidade
        novaLista = self.ler_estoque()
        novaLista[linha] = produto

        self.salveList(novaLista)

    def decrementar_produto_estoque(self, id_produto, quantidade):
        linha, produto = [(index, produto) for index, produto in enumerate(self.ler_estoque()) if produto ["id"] == id_produto][0]
        produto["quantidade"] -= quantidade
        novaLista = self.ler_estoque()
        novaLista[linha] = produto

        self.salveList(novaLista)

    def buscar_por_id_produto_estoque(self, id):
        try:
            produtoEncontrado = [produto for produto in self.ler_estoque() if produto["id"] == id][0]
            return produtoEncontrado
        except IndexError as e:
            raise ValueError("Produto não existe no sistema", e)

if __name__ == '__main__':
    estoque = Estoque()
    # produto = {
    #     "id": 2
    # }
    # estoque.add_novo_produto_estoque(produto)
    estoque.somar_produto_estoque(2, 20)